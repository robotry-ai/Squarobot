# Copyright 2026 robotry
# SPDX-License-Identifier: Apache-2.0
"""Build a map with SLAM Toolbox (online, asynchronous).

    # Simulation
    ros2 launch squarobot_slam slam.launch.py use_sim_time:=true
    # Real robot (run robot.launch.py on the robot first)
    ros2 launch squarobot_slam slam.launch.py

Drive around with teleop, then save the map:
    ros2 run nav2_map_server map_saver_cli -f ~/maps/my_room \
        --ros-args -p save_map_timeout:=10.0
"""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    use_sim_time = LaunchConfiguration('use_sim_time')

    return LaunchDescription([
        DeclareLaunchArgument(
            'use_sim_time', default_value='false', description='Use the simulation clock'),
        DeclareLaunchArgument(
            'slam_params_file',
            default_value=PathJoinSubstitution([
                FindPackageShare('squarobot_slam'), 'config', 'slam_toolbox.yaml']),
            description='SLAM Toolbox parameter file'),
        DeclareLaunchArgument('rviz', default_value='true', description='Open RViz2'),

        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(PathJoinSubstitution([
                FindPackageShare('slam_toolbox'), 'launch', 'online_async_launch.py'])),
            launch_arguments={
                'use_sim_time': use_sim_time,
                'slam_params_file': LaunchConfiguration('slam_params_file'),
            }.items()),

        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(PathJoinSubstitution([
                FindPackageShare('squarobot_bringup'), 'launch', 'rviz.launch.py'])),
            launch_arguments={'use_sim_time': use_sim_time}.items(),
            condition=IfCondition(LaunchConfiguration('rviz'))),
    ])
