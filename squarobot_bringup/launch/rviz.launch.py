# Copyright 2026 robotry
# SPDX-License-Identifier: Apache-2.0
"""Open RViz2 with the Squarobot view (map, scan, costmaps, plans, Nav2 tools).

Run it on your laptop while the robot (or simulation) is running:

    ros2 launch squarobot_bringup rviz.launch.py
    ros2 launch squarobot_bringup rviz.launch.py use_sim_time:=true
"""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument(
            'use_sim_time', default_value='false', description='Use the simulation clock'),
        DeclareLaunchArgument(
            'rviz_config',
            default_value=PathJoinSubstitution([
                FindPackageShare('squarobot_bringup'), 'rviz', 'squarobot.rviz']),
            description='RViz2 config file'),

        Node(
            package='rviz2',
            executable='rviz2',
            arguments=['-d', LaunchConfiguration('rviz_config')],
            parameters=[{'use_sim_time': LaunchConfiguration('use_sim_time')}],
            output='screen',
        ),
    ])
