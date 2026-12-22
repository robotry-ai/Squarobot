# Copyright 2026 robotry
# SPDX-License-Identifier: Apache-2.0
"""Send Squarobot to one place on the map with Nav2, and report the result.

Start navigation first (see squarobot_navigation), then:

    ros2 run squarobot_examples go_to_goal --ros-args -p x:=1.6 -p y:=-0.3
    ros2 run squarobot_examples go_to_goal --ros-args -p x:=0.0 -p y:=0.0 -p yaw:=1.57

x and y are metres in the map frame. yaw is the final heading in radians.
"""

import math

from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult
import rclpy


def main(args=None):
    rclpy.init(args=args)
    nav = BasicNavigator(node_name='go_to_goal')
    x = nav.declare_parameter('x', 1.6).value
    y = nav.declare_parameter('y', -0.3).value
    yaw = nav.declare_parameter('yaw', 0.0).value

    # By default this call also tells AMCL that the robot is at (0, 0), which is wrong
    # once it has moved. Naming another localizer skips that, and works with SLAM too.
    nav.waitUntilNav2Active(localizer='robot_localization')

    goal = PoseStamped()
    goal.header.frame_id = 'map'
    goal.header.stamp = nav.get_clock().now().to_msg()
    goal.pose.position.x = x
    goal.pose.position.y = y
    # A rotation about the z axis, written as a quaternion.
    goal.pose.orientation.z = math.sin(yaw / 2.0)
    goal.pose.orientation.w = math.cos(yaw / 2.0)

    try:
        nav.goToPose(goal)
        while not nav.isTaskComplete():
            feedback = nav.getFeedback()
            if feedback:
                nav.get_logger().info(
                    f'{feedback.distance_remaining:.2f} m to go',
                    throttle_duration_sec=2.0)

        if nav.getResult() == TaskResult.SUCCEEDED:
            nav.get_logger().info(f'Reached ({x:.2f}, {y:.2f})')
        else:
            nav.get_logger().error('Goal not reached. Is it on free floor, inside the map?')
    except KeyboardInterrupt:
        nav.cancelTask()

    nav.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
