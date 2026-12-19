# Copyright 2026 robotry
# SPDX-License-Identifier: Apache-2.0
"""Build a map with Google Cartographer (alternative to SLAM Toolbox).

    ros2 launch squarobot_slam cartographer.launch.py use_sim_time:=true

Needs: sudo apt install ros-$ROS_DISTRO-cartographer-ros
"""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    use_sim_time = LaunchConfiguration('use_sim_time')
    config_dir = PathJoinSubstitution([FindPackageShare('squarobot_slam'), 'config'])

    return LaunchDescription([
        DeclareLaunchArgument(
            'use_sim_time', default_value='false', description='Use the simulation clock'),
        DeclareLaunchArgument(
            'resolution', default_value='0.05', description='Map resolution (m/cell)'),
        DeclareLaunchArgument(
            'publish_period_sec', default_value='1.0', description='Map publish period (s)'),
        DeclareLaunchArgument('rviz', default_value='true', description='Open RViz2'),

        Node(
            package='cartographer_ros',
            executable='cartographer_node',
            name='cartographer_node',
            output='screen',
            parameters=[{'use_sim_time': use_sim_time}],
            arguments=['-configuration_directory', config_dir,
                       '-configuration_basename', 'cartographer.lua'],
        ),
        Node(
            package='cartographer_ros',
            executable='cartographer_occupancy_grid_node',
            name='cartographer_occupancy_grid_node',
            output='screen',
            parameters=[{'use_sim_time': use_sim_time}],
            arguments=['-resolution', LaunchConfiguration('resolution'),
                       '-publish_period_sec', LaunchConfiguration('publish_period_sec')],
        ),

        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(PathJoinSubstitution([
                FindPackageShare('squarobot_bringup'), 'launch', 'rviz.launch.py'])),
            launch_arguments={'use_sim_time': use_sim_time}.items(),
            condition=IfCondition(LaunchConfiguration('rviz'))),
    ])
