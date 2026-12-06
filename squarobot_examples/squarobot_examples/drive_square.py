# Copyright 2026 Robotry
# SPDX-License-Identifier: Apache-2.0
"""Drive a square using wheel odometry as feedback.

A first exercise in closed-loop control: drive straight until /odom says we
have covered one side, then turn until /odom says we have turned 90 degrees.

    ros2 run squarobot_examples drive_square --ros-args -p side:=0.5
"""

import math

from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry
import rclpy
from rclpy.node import Node


def yaw_from_quaternion(q):
    return math.atan2(2.0 * (q.w * q.z + q.x * q.y), 1.0 - 2.0 * (q.y * q.y + q.z * q.z))


def angle_diff(a, b):
    """Smallest signed difference a - b, in [-pi, pi]."""
    return math.atan2(math.sin(a - b), math.cos(a - b))


class DriveSquare(Node):

    def __init__(self):
        super().__init__('drive_square')
        self.side = self.declare_parameter('side', 0.5).value          # metres
        self.speed = self.declare_parameter('speed', 0.10).value       # m/s
        self.turn_speed = self.declare_parameter('turn_speed', 0.6).value  # rad/s
        self.laps = self.declare_parameter('laps', 1).value

        self.cmd_pub = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(Odometry, 'odom', self.on_odom, 10)
        self.timer = self.create_timer(0.05, self.step)

        self.pose = None            # (x, y, yaw)
        self.segment_start = None
        self.state = 'straight'
        self.sides_done = 0
        self.get_logger().info(
            f'Driving a {self.side:.2f} m square, {self.laps} lap(s). Waiting for /odom...')

    def on_odom(self, msg):
        p = msg.pose.pose
        self.pose = (p.position.x, p.position.y, yaw_from_quaternion(p.orientation))

    def step(self):
        if self.pose is None:
            return
        if self.segment_start is None:
            self.segment_start = self.pose

        x0, y0, yaw0 = self.segment_start
        x, y, yaw = self.pose
        cmd = Twist()

        if self.state == 'straight':
            if math.hypot(x - x0, y - y0) < self.side:
                cmd.linear.x = self.speed
            else:
                self.state, self.segment_start = 'turn', self.pose
        elif self.state == 'turn':
            remaining = math.pi / 2.0 - abs(angle_diff(yaw, yaw0))
            if remaining > 0.02:
                # Slow down near the end of the turn so we do not overshoot.
                cmd.angular.z = max(0.2, min(self.turn_speed, 2.0 * remaining))
            else:
                self.sides_done += 1
                self.get_logger().info(f'Side {self.sides_done} done')
                if self.sides_done >= 4 * self.laps:
                    self.state = 'done'
                else:
                    self.state, self.segment_start = 'straight', self.pose
        else:
            self.cmd_pub.publish(Twist())
            self.get_logger().info('Square complete.')
            self.timer.cancel()
            raise SystemExit

        self.cmd_pub.publish(cmd)


def main(args=None):
    rclpy.init(args=args)
    node = DriveSquare()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, SystemExit):
        pass
    finally:
        if rclpy.ok():
            node.cmd_pub.publish(Twist())   # always leave the robot stopped
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
