# Copyright 2026 Robotry
# SPDX-License-Identifier: Apache-2.0
"""Wander around and steer away from obstacles using only the LiDAR.

The robot drives forward. When something is closer than `stop_distance`
in front, it turns towards the side with more free space.

    ros2 run squarobot_examples obstacle_avoidance --ros-args -p stop_distance:=0.35
"""

import math

from geometry_msgs.msg import Twist
import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import LaserScan


class ObstacleAvoidance(Node):

    def __init__(self):
        super().__init__('obstacle_avoidance')
        self.stop_distance = self.declare_parameter('stop_distance', 0.35).value
        self.speed = self.declare_parameter('speed', 0.12).value
        self.turn_speed = self.declare_parameter('turn_speed', 0.8).value
        self.front_angle = math.radians(self.declare_parameter('front_angle_deg', 30.0).value)

        self.cmd_pub = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)
        self.get_logger().info('Obstacle avoidance running. Ctrl+C to stop.')

    def sector_min(self, scan, start, end):
        """Closest valid range between two angles (radians)."""
        best = math.inf
        for i, r in enumerate(scan.ranges):
            a = math.atan2(math.sin(scan.angle_min + i * scan.angle_increment),
                           math.cos(scan.angle_min + i * scan.angle_increment))
            if start <= a <= end and scan.range_min < r < scan.range_max:
                best = min(best, r)
        return best

    def on_scan(self, scan):
        front = self.sector_min(scan, -self.front_angle, self.front_angle)
        left = self.sector_min(scan, self.front_angle, math.pi / 2)
        right = self.sector_min(scan, -math.pi / 2, -self.front_angle)

        cmd = Twist()
        if front > self.stop_distance:
            cmd.linear.x = self.speed
            # Drift gently away from whichever side is closer.
            if min(left, right) < self.stop_distance:
                cmd.angular.z = 0.3 if left > right else -0.3
        else:
            cmd.angular.z = self.turn_speed if left > right else -self.turn_speed
        self.cmd_pub.publish(cmd)


def main(args=None):
    rclpy.init(args=args)
    node = ObstacleAvoidance()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        if rclpy.ok():
            node.cmd_pub.publish(Twist())
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
