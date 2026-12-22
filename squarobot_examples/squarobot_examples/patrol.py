# Copyright 2026 robotry
# SPDX-License-Identifier: Apache-2.0
"""Patrol a list of waypoints with Nav2, forever or for a set number of loops.

Start navigation first (see squarobot_navigation), then:

    ros2 run squarobot_examples patrol
    ros2 run squarobot_examples patrol --ros-args -p loops:=2 \
        -p waypoints:="[1.5, -1.3, -1.5, 1.5, 0.0, 0.0]"

waypoints is a flat list of x, y pairs in the map frame. The defaults visit
the rooms of the squarobot_arena world.
"""

import math

from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult
import rclpy

DEFAULT_WAYPOINTS = [1.6, -0.3, 1.6, 0.6, -0.2, 1.4, -1.6, -0.3, 0.0, 0.0]


def make_pose(navigator, x, y, yaw):
    pose = PoseStamped()
    pose.header.frame_id = 'map'
    pose.header.stamp = navigator.get_clock().now().to_msg()
    pose.pose.position.x = x
    pose.pose.position.y = y
    pose.pose.orientation.z = math.sin(yaw / 2.0)
    pose.pose.orientation.w = math.cos(yaw / 2.0)
    return pose


def main(args=None):
    rclpy.init(args=args)
    nav = BasicNavigator(node_name='patrol')
    flat = nav.declare_parameter('waypoints', DEFAULT_WAYPOINTS).value
    loops = nav.declare_parameter('loops', 0).value   # 0 = forever

    if len(flat) < 2 or len(flat) % 2:
        nav.get_logger().error('waypoints must be a flat list of x, y pairs')
        rclpy.shutdown()
        return
    points = list(zip(flat[0::2], flat[1::2]))

    # By default this call also tells AMCL that the robot is at (0, 0), which is wrong
    # once it has moved. Naming another localizer skips that, and works with SLAM too.
    nav.waitUntilNav2Active(localizer='robot_localization')

    done = 0
    try:
        while rclpy.ok() and (loops == 0 or done < loops):
            # Face each waypoint towards the next one.
            poses = []
            for i, (x, y) in enumerate(points):
                nx, ny = points[(i + 1) % len(points)]
                poses.append(make_pose(nav, x, y, math.atan2(ny - y, nx - x)))

            nav.followWaypoints(poses)
            while not nav.isTaskComplete():
                feedback = nav.getFeedback()
                if feedback:
                    nav.get_logger().info(
                        f'Loop {done + 1}: heading to waypoint '
                        f'{feedback.current_waypoint + 1}/{len(poses)}',
                        throttle_duration_sec=5.0)

            result = nav.getResult()
            if result == TaskResult.SUCCEEDED:
                done += 1
                nav.get_logger().info(f'Loop {done} complete')
            else:
                nav.get_logger().warn(f'Patrol stopped: {result}')
                break
    except KeyboardInterrupt:
        nav.cancelTask()

    nav.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
