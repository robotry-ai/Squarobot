# Copyright 2026 Robotry
# SPDX-License-Identifier: Apache-2.0
"""Simulation plus gesture control in one command.

    ros2 launch squarobot_gesture gesture_sim.launch.py
    ros2 launch squarobot_gesture gesture_sim.launch.py camera:=1 slam:=true
"""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('camera', default_value='0', description='Webcam index'),
        DeclareLaunchArgument(
            'slam', default_value='false', description='Also build a map while you drive'),

        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(PathJoinSubstitution([
                FindPackageShare('squarobot_gazebo'), 'launch', 'simulation.launch.py']))),

        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(PathJoinSubstitution([
                FindPackageShare('squarobot_slam'), 'launch', 'slam.launch.py'])),
            launch_arguments={'use_sim_time': 'true'}.items(),
            condition=IfCondition(LaunchConfiguration('slam'))),

        Node(
            package='squarobot_gesture',
            executable='gesture_teleop',
            output='screen',
            parameters=[{'camera': LaunchConfiguration('camera'), 'use_sim_time': True}],
        ),
    ])
