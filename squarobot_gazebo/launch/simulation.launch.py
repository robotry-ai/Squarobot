# Copyright 2026 Robotry
# SPDX-License-Identifier: Apache-2.0
"""Start Gazebo Classic with Squarobot in a world.

    ros2 launch squarobot_gazebo simulation.launch.py
    ros2 launch squarobot_gazebo simulation.launch.py world:=large_room
    ros2 launch squarobot_gazebo simulation.launch.py gui:=false     # headless
"""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    gazebo_ros = FindPackageShare('gazebo_ros')
    world_file = PathJoinSubstitution([
        FindPackageShare('squarobot_gazebo'), 'worlds',
        [LaunchConfiguration('world'), '.world']])

    return LaunchDescription([
        DeclareLaunchArgument(
            'world', default_value='squarobot_arena',
            description='World name from squarobot_gazebo/worlds: squarobot_arena or large_room'),
        DeclareLaunchArgument('gui', default_value='true', description='Open the Gazebo window'),
        DeclareLaunchArgument('x', default_value='0.0', description='Spawn x (m)'),
        DeclareLaunchArgument('y', default_value='0.0', description='Spawn y (m)'),
        DeclareLaunchArgument('yaw', default_value='0.0', description='Spawn heading (rad)'),

        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                PathJoinSubstitution([gazebo_ros, 'launch', 'gzserver.launch.py'])),
            launch_arguments={'world': world_file, 'verbose': 'false'}.items()),

        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                PathJoinSubstitution([gazebo_ros, 'launch', 'gzclient.launch.py'])),
            condition=IfCondition(LaunchConfiguration('gui'))),

        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(PathJoinSubstitution([
                FindPackageShare('squarobot_description'), 'launch', 'description.launch.py'])),
            launch_arguments={'use_sim_time': 'true'}.items()),

        Node(
            package='gazebo_ros',
            executable='spawn_entity.py',
            arguments=[
                '-entity', 'squarobot',
                '-topic', 'robot_description',
                '-x', LaunchConfiguration('x'),
                '-y', LaunchConfiguration('y'),
                '-z', '0.01',
                '-Y', LaunchConfiguration('yaw'),
            ],
            output='screen',
        ),
    ])
