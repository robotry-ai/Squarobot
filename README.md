<p align="center">
  <img src="WhatsApp Image 2026-04-27 at 5.55.15 PM.jpeg" width="100%">
</p>

# Squarobot

# Squarobot: ROS2 Autonomous Navigation System

![ROS2 Humble](https://img.shields.io/badge/ROS2-Humble-blue)
![ROS2 Jazzy](https://img.shields.io/badge/ROS2-Jazzy-purple)
![Simulator](https://img.shields.io/badge/Simulator-Gazebo-orange)
![SLAM](https://img.shields.io/badge/SLAM-Toolbox-green)
![Nav2](https://img.shields.io/badge/Nav2-Navigation2-red)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## Overview

This project demonstrates autonomous mobile robot mapping and navigation using ROS2.

The robot first builds a map of the environment using SLAM Toolbox.  
After the map is created, Navigation2 is used for localization and autonomous path planning.

The system uses LiDAR and odometry data for mapping and localization.  
Simulation is performed in Gazebo and visualization is done using RViz2.

---

## Technologies Used

| Technology                | Description                              |
|--------------------------|------------------------------------------|
| ROS2 Humble / Jazzy      | Robotics middleware framework            |
| Gazebo                   | 3D robotics simulation environment       |
| SLAM Toolbox             | Real-time mapping and localization       |
| Navigation2 (Nav2)       | Autonomous navigation stack              |
| RViz2                    | Robot visualization and debugging        |
| Teleop Twist Keyboard    | Manual robot control                     |

---

## System Requirements

Before running this project, ensure the following software and environment are properly installed:

### Software

- Ubuntu 22.04 (recommended)
- ROS2 (Humble / Jazzy)
- Gazebo Simulator
- SLAM Toolbox
- Navigation2 (Nav2)
- RViz2
- Teleop Twist Keyboard

### ROS2 Packages Installation

```bash
sudo apt update
sudo apt install ros-humble-navigation2
sudo apt install ros-humble-nav2-bringup
sudo apt install ros-humble-slam-toolbox
sudo apt install ros-humble-teleop-twist-keyboard
```

### Workspace Requirements

- ROS2 workspace created using `colcon`
- All project packages placed inside the `src/` directory

Project packages:

- squarobot_gazebo
- squarobot_urdf
- squarobot_lidar
- squarobot_slam
- squarobot_nav
- ydlidar_ros2_driver

### Build Instructions

```bash
colcon build
source install/setup.bash
```

### Notes

- Ensure ROS2 environment is sourced before running any commands  
- Use separate terminals for SLAM, navigation, and teleoperation  
- Verify all dependencies are installed to avoid runtime errors  
## Repository Structure

The project follows a modular ROS2 workspace design.

```plaintext
squarobot/
├── squarobot_gazebo/        # Gazebo simulation worlds and launch files
├── squarobot_urdf/          # Robot description (URDF/Xacro, meshes)
├── squarobot_lidar/         # LiDAR integration and sensor launch files
├── squarobot_slam/          # SLAM Toolbox configuration and mapping
├── squarobot_nav/           # Navigation2 configuration and launch files
├── ydlidar_ros2_driver/     # YDLiDAR ROS2 driver
```

---

## How to Run

Open multiple terminals and run the following commands step by step.

---

### 1. Launch Robot Model in RViz2

```bash
ros2 launch squarobot_urdf squaro.launch.py
```

Loads the robot model and visualizes sensor data in RViz2.

---

### 2. Launch Robot in Gazebo and RViz2

```bash
ros2 launch samplebot_description samplebot.launch.py use_sim_time:=True
```
<img src="Screenshot from 2026-04-25 19-18-15.png" width="100%">

---

### 3. Start SLAM (Mapping)

```bash
ros2 launch bot_slam online_async_launch.py
```
<img src="Screenshot from 2026-04-25 22-17-42.png" width="100%">

This starts SLAM Toolbox and generates a real-time map using LiDAR and odometry.

---

### 4. Manual Teleoperation

```bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard
```

Use keyboard keys to move the robot and explore the environment.

---

### 5. Save the Map

```bash
ros2 run nav2_map_server map_saver_cli -f map
```

This saves the generated map as:

- map.yaml  
- map.pgm  

---

### Important Rule

Stop SLAM before starting navigation:

Press Ctrl + C

---

### 6. Start Localization

```bash
ros2 launch bot_nav localization_launch.py map:=/absolute/path/to/map.yaml use_sim_time:=True
```

<img src="Screenshot from 2026-04-25 22-18-18.png" width="100%">


This loads the saved map and starts AMCL localization.

Use "2D Pose Estimate" in RViz2 to set the robot's initial position.

---

### 7. Start Navigation

```bash
ros2 launch bot_nav navigation_launch.py
```
<img src="Screenshot from 2026-04-25 22-22-21.png" width="100%">


Use "2D Nav Goal" in RViz2 to send a goal.  
The robot will automatically plan and navigate to the target.

---

## Additional Commands (Hardware / Extended Setup)

### Start LiDAR Sensor

```bash
ros2 launch squarobot_lidar lidar.launch.py
```

Publishes laser scan data to the `/scan` topic.

---

### Start Motor Controller

```bash
ros2 run squarobot_hardware odom_reset
```

Initializes motor control and publishes odometry data to `/odom`.

---


## Applications

This project demonstrates core concepts and technologies used in real-world robotics systems, including:

- Autonomous mobile robots for warehouse and logistics automation  
- Service robots for indoor navigation and assistance  
- Industrial AGVs (Automated Guided Vehicles)  
- Inspection and surveillance robots  
- Robotics research and academic experimentation  

---

## Project Demonstration

This repository includes a simulation-based demonstration of:

- Real-time environment mapping using SLAM  
- Robot localization using AMCL  
- Autonomous navigation using Navigation2  

You can record and attach a demo video showing the complete workflow, including mapping and goal-based navigation in RViz2 and Gazebo.

---

## Future Improvements

The project can be extended with the following enhancements:

- Integration with real robot hardware  
- Advanced obstacle avoidance and dynamic replanning  
- Multi-robot coordination and navigation  
- Sensor fusion with camera and depth sensors  
- Path optimization and performance tuning  
- Integration with perception and AI-based modules  

## Output

- Real-time map generation using SLAM  
- Robot localization using AMCL  
- Autonomous navigation using Navigation2  

---

## Author

Robotry 
