# Copyright 2026 robotry
# SPDX-License-Identifier: Apache-2.0
"""Navigate Squarobot autonomously with Nav2 on a saved map.

    # Simulation (map of the arena is included, start pose set for you)
    ros2 launch squarobot_navigation navigation.launch.py use_sim_time:=true set_initial_pose:=true

    # Real robot, with your own map
    ros2 launch squarobot_navigation navigation.launch.py map:=$HOME/maps/my_room.yaml

    # Map and navigate at the same time (no saved map needed)
    ros2 launch squarobot_navigation navigation.launch.py slam:=True use_sim_time:=true

In RViz2: set "2D Pose Estimate" (if not set automatically), then click "Nav2 Goal".
"""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare
from nav2_common.launch import RewrittenYaml


def generate_launch_description():
    pkg = FindPackageShare('squarobot_navigation')
    use_sim_time = LaunchConfiguration('use_sim_time')

    # Fill the start pose into the parameter file before Nav2 reads it.
    params = RewrittenYaml(
        source_file=LaunchConfiguration('params_file'),
        param_rewrites={
            'set_initial_pose': LaunchConfiguration('set_initial_pose'),
            'x': LaunchConfiguration('x'),
            'y': LaunchConfiguration('y'),
            'yaw': LaunchConfiguration('yaw'),
        },
        convert_types=True)

    return LaunchDescription([
        DeclareLaunchArgument(
            'use_sim_time', default_value='false', description='Use the simulation clock'),
        DeclareLaunchArgument(
            'map',
            default_value=PathJoinSubstitution([pkg, 'maps', 'squarobot_arena.yaml']),
            description='Map yaml file (ignored when slam:=true)'),
        DeclareLaunchArgument(
            'params_file',
            default_value=PathJoinSubstitution([pkg, 'config', 'nav2_params.yaml']),
            description='Nav2 parameter file'),
        DeclareLaunchArgument(
            # Capitalised on purpose: nav2_bringup evaluates this as a Python expression.
            'slam', default_value='False',
            description='Run SLAM instead of a saved map (True/False)'),
        DeclareLaunchArgument(
            'set_initial_pose', default_value='false',
            description='Tell AMCL the start pose (x, y, yaw) instead of clicking it in RViz2'),
        DeclareLaunchArgument('x', default_value='0.0', description='Start x (m)'),
        DeclareLaunchArgument('y', default_value='0.0', description='Start y (m)'),
        DeclareLaunchArgument('yaw', default_value='0.0', description='Start heading (rad)'),
        DeclareLaunchArgument('rviz', default_value='true', description='Open RViz2'),

        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(PathJoinSubstitution([
                FindPackageShare('nav2_bringup'), 'launch', 'bringup_launch.py'])),
            launch_arguments={
                'map': LaunchConfiguration('map'),
                'params_file': params,
                'use_sim_time': use_sim_time,
                'slam': LaunchConfiguration('slam'),
                'autostart': 'true',
            }.items()),

        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(PathJoinSubstitution([
                FindPackageShare('squarobot_bringup'), 'launch', 'rviz.launch.py'])),
            launch_arguments={'use_sim_time': use_sim_time}.items(),
            condition=IfCondition(LaunchConfiguration('rviz'))),
    ])
