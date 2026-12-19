# Copyright 2026 robotry
# SPDX-License-Identifier: Apache-2.0
"""Drive Squarobot with hand gestures seen by a webcam.

    ros2 run squarobot_gesture gesture_teleop
    ros2 run squarobot_gesture gesture_teleop --ros-args -p camera:=1 -p max_linear:=0.12

Publishes geometry_msgs/Twist on /cmd_vel at 20 Hz. The robot stops when no hand
is seen for `hand_timeout` seconds, and as soon as the node exits.
Press q in the camera window to quit.
"""

import os
import urllib.request

import cv2
from geometry_msgs.msg import Twist
import mediapipe as mp
from mediapipe.tasks.python import BaseOptions
from mediapipe.tasks.python import vision
import rclpy
from rclpy.node import Node

from squarobot_gesture.gestures import classify, COMMANDS, GESTURE_HELP, GestureFilter, ramp

MODEL_URL = ('https://storage.googleapis.com/mediapipe-models/hand_landmarker/'
             'hand_landmarker/float16/latest/hand_landmarker.task')
DEFAULT_MODEL = os.path.join(
    os.path.expanduser('~'), '.cache', 'squarobot_gesture', 'hand_landmarker.task')

# Hand skeleton for drawing: pairs of landmark indices
CONNECTIONS = [(0, 1), (1, 2), (2, 3), (3, 4), (0, 5), (5, 6), (6, 7), (7, 8),
               (5, 9), (9, 10), (10, 11), (11, 12), (9, 13), (13, 14), (14, 15),
               (15, 16), (13, 17), (17, 18), (18, 19), (19, 20), (0, 17)]


def ensure_model(path, logger):
    if os.path.isfile(path):
        return path
    os.makedirs(os.path.dirname(path), exist_ok=True)
    logger.info(f'Downloading the hand model (about 8 MB) to {path} ...')
    urllib.request.urlretrieve(MODEL_URL, path)
    return path


class GestureTeleop(Node):

    def __init__(self):
        super().__init__('gesture_teleop')
        self.max_linear = float(self.declare_parameter('max_linear', 0.15).value)
        self.max_angular = float(self.declare_parameter('max_angular', 0.8).value)
        self.linear_accel = float(self.declare_parameter('linear_accel', 0.5).value)
        self.angular_accel = float(self.declare_parameter('angular_accel', 2.0).value)
        self.hand_timeout = float(self.declare_parameter('hand_timeout', 0.5).value)
        self.show_window = bool(self.declare_parameter('show_window', True).value)
        camera = self.declare_parameter('camera', 0).value
        model = self.declare_parameter('model_path', DEFAULT_MODEL).value
        frames = self.declare_parameter('confirm_frames', 3).value

        self.cap = cv2.VideoCapture(int(camera))
        if not self.cap.isOpened():
            raise RuntimeError(f'Cannot open camera {camera}. Try -p camera:=1')
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

        options = vision.HandLandmarkerOptions(
            base_options=BaseOptions(model_asset_path=ensure_model(model, self.get_logger())),
            running_mode=vision.RunningMode.VIDEO,
            num_hands=1,
            min_hand_detection_confidence=0.6,
            min_hand_presence_confidence=0.6,
            min_tracking_confidence=0.6)
        self.landmarker = vision.HandLandmarker.create_from_options(options)

        self.filter = GestureFilter(frames)
        self.cmd_pub = self.create_publisher(Twist, 'cmd_vel', 10)
        self.dt = 0.05
        self.linear = 0.0
        self.angular = 0.0
        self.last_hand = self.get_clock().now()
        self.start_ns = self.last_hand.nanoseconds
        self.timer = self.create_timer(self.dt, self.step)

        self.get_logger().info('Gesture teleop ready. Gestures:')
        for shape, action in GESTURE_HELP:
            self.get_logger().info(f'  {shape:32s} -> {action}')

    def step(self):
        ok, frame = self.cap.read()
        if not ok:
            self.get_logger().warning('Camera frame not received', throttle_duration_sec=2.0)
            self.publish('stop')
            return
        frame = cv2.flip(frame, 1)    # mirror, so moving your hand left looks left
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        now = self.get_clock().now()
        stamp_ms = (now.nanoseconds - self.start_ns) // 1_000_000
        result = self.landmarker.detect_for_video(
            mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb), stamp_ms)

        raw = 'stop'
        if result.hand_landmarks:
            h, w = frame.shape[:2]
            points = [(lm.x * w, lm.y * h) for lm in result.hand_landmarks[0]]
            raw = classify(points)
            self.last_hand = now
            self.draw_hand(frame, points)
        elif (now - self.last_hand).nanoseconds * 1e-9 < self.hand_timeout:
            # Hand lost for a moment (motion blur): keep the last command briefly.
            raw = self.filter.current

        gesture = self.filter.update(raw)
        self.publish(gesture)

        if self.show_window:
            self.draw_status(frame, gesture)
            cv2.imshow('Squarobot gesture control (q to quit)', frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                raise SystemExit

    def publish(self, gesture):
        lin_scale, ang_scale = COMMANDS[gesture]
        self.linear = ramp(self.linear, lin_scale * self.max_linear, self.linear_accel * self.dt)
        self.angular = ramp(self.angular, ang_scale * self.max_angular,
                            self.angular_accel * self.dt)
        msg = Twist()
        msg.linear.x = self.linear
        msg.angular.z = self.angular
        self.cmd_pub.publish(msg)

    @staticmethod
    def draw_hand(frame, points):
        pts = [(int(x), int(y)) for x, y in points]
        for a, b in CONNECTIONS:
            cv2.line(frame, pts[a], pts[b], (0, 200, 255), 2)
        for p in pts:
            cv2.circle(frame, p, 4, (255, 255, 255), -1)

    def draw_status(self, frame, gesture):
        colour = (0, 0, 255) if gesture == 'stop' else (0, 200, 0)
        cv2.rectangle(frame, (0, 0), (frame.shape[1], 48), (30, 30, 30), -1)
        cv2.putText(frame, gesture.upper(), (12, 34), cv2.FONT_HERSHEY_SIMPLEX, 1.0, colour, 2)
        cv2.putText(frame, f'v={self.linear:+.2f} m/s  w={self.angular:+.2f} rad/s',
                    (220, 32), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (230, 230, 230), 1)

    def shutdown(self):
        self.cmd_pub.publish(Twist())
        self.cap.release()
        self.landmarker.close()
        if self.show_window:
            cv2.destroyAllWindows()


def main(args=None):
    rclpy.init(args=args)
    node = None
    try:
        node = GestureTeleop()
        rclpy.spin(node)
    except (KeyboardInterrupt, SystemExit):
        pass
    finally:
        if node is not None:
            node.shutdown()
            node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
