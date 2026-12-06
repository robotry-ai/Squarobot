# Copyright 2026 Robotry
# SPDX-License-Identifier: Apache-2.0
"""Bring up the real Squarobot. Run this on the robot's onboard computer.

Starts:
  * robot_state_publisher with the Squarobot URDF
  * joint_state_publisher (wheel joints)
  * the YDLiDAR X2 driver  -> /scan
  * the Squarobot base driver (pre-installed by Robotry) -> /odom, odom->base_link TF,
    listens on /cmd_vel. See docs/hardware_interface.md.

    ros2 launch squarobot_bringup robot.launch.py
    ros2 launch squarobot_bringup robot.launch.py lidar_port:=/dev/ttyUSB1
    ros2 launch squarobot_bringup robot.launch.py start_base:=false   # LiDAR + TF only
"""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    bringup = FindPackageShare('squarobot_bringup')

    return LaunchDescription([
        DeclareLaunchArgument(
            'lidar_port', default_value='/dev/ttyUSB0',
            description='Serial port of the YDLiDAR X2'),
        DeclareLaunchArgument(
            'lidar_params',
            default_value=PathJoinSubstitution([bringup, 'config', 'ydlidar_x2.yaml']),
            description='YDLiDAR parameter file'),
        DeclareLaunchArgument(
            'start_lidar', default_value='true', description='Start the LiDAR driver'),
        DeclareLaunchArgument(
            'start_base', default_value='true',
            description='Start the motor/odometry driver (pre-installed on the robot)'),
        DeclareLaunchArgument(
            'base_package', default_value='squarobot_hardware',
            description='Package of the motor/odometry driver'),
        DeclareLaunchArgument(
            'base_executable', default_value='odom_reset',
            description='Executable of the motor/odometry driver'),

        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(PathJoinSubstitution([
                FindPackageShare('squarobot_description'), 'launch', 'description.launch.py'])),
            launch_arguments={'use_sim_time': 'false'}.items()),

        Node(
            package='joint_state_publisher',
            executable='joint_state_publisher',
            name='joint_state_publisher',
        ),

        Node(
            package='ydlidar_ros2_driver',
            executable='ydlidar_ros2_driver_node',
            name='ydlidar_ros2_driver_node',
            output='screen',
            emulate_tty=True,
            parameters=[LaunchConfiguration('lidar_params'),
                        {'port': LaunchConfiguration('lidar_port')}],
            condition=IfCondition(LaunchConfiguration('start_lidar')),
        ),

        Node(
            package=LaunchConfiguration('base_package'),
            executable=LaunchConfiguration('base_executable'),
            output='screen',
            condition=IfCondition(LaunchConfiguration('start_base')),
        ),
    ])
