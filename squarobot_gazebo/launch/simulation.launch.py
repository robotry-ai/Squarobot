# Copyright 2026 robotry
# SPDX-License-Identifier: Apache-2.0
"""Start Gazebo Harmonic with Squarobot in a world.

    ros2 launch squarobot_gazebo simulation.launch.py
    ros2 launch squarobot_gazebo simulation.launch.py world:=large_room
    ros2 launch squarobot_gazebo simulation.launch.py gui:=false     # headless
"""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import IfCondition, UnlessCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    pkg = FindPackageShare('squarobot_gazebo')
    world_file = PathJoinSubstitution([pkg, 'worlds', [LaunchConfiguration('world'), '.sdf']])
    gz_sim = PathJoinSubstitution([FindPackageShare('ros_gz_sim'), 'launch', 'gz_sim.launch.py'])

    return LaunchDescription([
        DeclareLaunchArgument(
            'world', default_value='squarobot_arena',
            description='World name from squarobot_gazebo/worlds: squarobot_arena or large_room'),
        DeclareLaunchArgument('gui', default_value='true', description='Open the Gazebo window'),
        DeclareLaunchArgument('x', default_value='0.0', description='Spawn x (m)'),
        DeclareLaunchArgument('y', default_value='0.0', description='Spawn y (m)'),
        DeclareLaunchArgument('yaw', default_value='0.0', description='Spawn heading (rad)'),

        # -r: start running. -s: server only (no window).
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(gz_sim),
            launch_arguments={'gz_args': ['-r -v 2 ', world_file],
                              'on_exit_shutdown': 'true'}.items(),
            condition=IfCondition(LaunchConfiguration('gui'))),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(gz_sim),
            launch_arguments={'gz_args': ['-r -s -v 2 ', world_file],
                              'on_exit_shutdown': 'true'}.items(),
            condition=UnlessCondition(LaunchConfiguration('gui'))),

        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(PathJoinSubstitution([
                FindPackageShare('squarobot_description'), 'launch', 'description.launch.py'])),
            launch_arguments={'use_sim_time': 'true'}.items()),

        Node(
            package='ros_gz_sim',
            executable='create',
            arguments=[
                '-name', 'squarobot',
                '-topic', 'robot_description',
                '-x', LaunchConfiguration('x'),
                '-y', LaunchConfiguration('y'),
                '-z', '0.01',
                '-Y', LaunchConfiguration('yaw'),
            ],
            output='screen',
        ),

        Node(
            package='ros_gz_bridge',
            executable='parameter_bridge',
            parameters=[{
                'config_file': PathJoinSubstitution([pkg, 'config', 'gz_bridge.yaml']),
                'use_sim_time': True,
            }],
            output='screen',
        ),
    ])
