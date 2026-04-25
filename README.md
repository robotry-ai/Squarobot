# Squarobot

ROS2-based autonomous robot system integrating SLAM and Navigation2 for mapping, localization, and path planning in Gazebo with RViz2 visualization.

---

## Overview

This project demonstrates autonomous mobile robot mapping and navigation using ROS2.

The robot first builds a map of the environment using SLAM Toolbox.  
After the map is created, Navigation2 is used for localization and autonomous path planning.

The system uses LiDAR and odometry data for mapping and localization.  
Simulation is performed in Gazebo and visualization is done using RViz2.

---

## Technologies Used

- ROS2 (Humble / Jazzy)
- Gazebo Simulator
- SLAM Toolbox
- Navigation2 (Nav2)
- RViz2

---
## Repository Structure

The project follows a modular ROS2 workspace design, separating simulation, perception, navigation, and hardware interfaces into dedicated packages.

squarobot/
├── squarobot_gazebo/          # Gazebo simulation worlds and launch files
├── squarobot_urdf/            # Robot description (URDF/Xacro, meshes)
├── squarobot_lidar/           # LiDAR integration and sensor launch files
├── squarobot_slam/            # SLAM Toolbox configuration and mapping
├── squarobot_nav/             # Navigation2 configuration and launch files
├── ydlidar_ros2_driver/       # YDLiDAR ROS2 driver package

## System Architecture

The system is designed using a modular ROS2 architecture where each component communicates through topics and services.

                   +----------------------+
                   |      Gazebo          |
                   |  (Simulation World)  |
                   +----------+-----------+
                              |
                              v
                   +----------------------+
                   |   Robot Model        |
                   |   (URDF / Xacro)     |
                   +----------+-----------+
                              |
          +-------------------+-------------------+
          |                                       |
          v                                       v
+----------------------+              +----------------------+
|      LiDAR Sensor    |              |     Odometry         |
|   (/scan topic)      |              |     (/odom topic)    |
+----------+-----------+              +----------+-----------+
           |                                       |
           +-------------------+-------------------+
                               |
                               v
                   +----------------------+
                   |    SLAM Toolbox      |
                   |  (Mapping + TF)      |
                   +----------+-----------+
                              |
                              v
                   +----------------------+
                   |     Map Server       |
                   |   (map.yaml / pgm)   |
                   +----------+-----------+
                              |
                              v
                   +----------------------+
                   |    Localization      |
                   |       (AMCL)         |
                   +----------+-----------+
                              |
                              v
                   +----------------------+
                   |    Navigation2       |
                   |  (Path Planning)     |
                   +----------+-----------+
                              |
                              v
                   +----------------------+
                   |   Velocity Commands  |
                   |      (/cmd_vel)      |
                   +----------+-----------+
                              |
                              v
                   +----------------------+
                   |    Robot Motion      |
                   +----------------------+
## How to Run

Open multiple terminals and run the following commands step by step.

---

### 1. Launch Robot in Gazebo and RViz2
ros2 launch samplebot_description samplebot.launch.py use_sim_time:=True

This launches the robot model in Gazebo and opens RViz2 for visualization.

---

### 2. Start SLAM (Mapping)
ros2 launch bot_slam online_async_launch.py

This starts SLAM Toolbox and generates a real-time map using LiDAR and odometry.

---

### 3. Manual Teleoperation
ros2 run teleop_twist_keyboard teleop_twist_keyboard

Use keyboard keys to move the robot and explore the environment.

---

### 4. Save the Map
ros2 run nav2_map_server map_saver_cli -f map

This saves the generated map as:

- map.yaml  
- map.pgm  

---

### Important Rule

Stop SLAM before starting navigation:
Ctrl + C
---

### 5. Start Localization
ros2 launch bot_nav localization_launch.py map:=/absolute/path/to/map.yaml use_sim_time:=True

This loads the saved map and starts AMCL localization.

Use "2D Pose Estimate" in RViz2 to set the robot's initial position.

---

### 6. Start Navigation
ros2 launch bot_nav navigation_launch.py

Use "2D Nav Goal" in RViz2 to send a goal.  
The robot will automatically plan and navigate to the target.

---

## Additional Commands (Hardware / Extended Setup)

### Start LiDAR Sensor
ros2 launch squarobot_lidar lidar.launch.py

Publishes laser scan data to the `/scan` topic.

---

### Start Motor Controller
ros2 run squarobot_hardware odom_reset

Initializes motor control and publishes odometry data to `/odom`.

---

### Launch Robot Model in RViz2
ros2 launch squarobot_urdf squaro.launch.py

Loads the robot model and visualizes sensor data in RViz2.

---

## Workflow Summary

1. Launch robot in Gazebo  
2. Start SLAM  
3. Move robot using keyboard  
4. Save the map  
5. Stop SLAM  
6. Start localization  
7. Start navigation  

---

## ROS2 Version Support

- main branch: ROS2 Humble  
- jazzy branch: ROS2 Jazzy  

Switch branch using:

git checkout jazzy

---

## Output

- Real-time map generation using SLAM  
- Robot localization using AMCL  
- Autonomous navigation using Navigation2  

---

## Author

Robotry 
