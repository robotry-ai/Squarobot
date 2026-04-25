# Squarobot
ROS2-based autonomous robot system integrating SLAM and Navigation2 for mapping and path planning in Gazebo with RViz2 visualization.
# ROS2 SLAM and Navigation2 Autonomous Robot Simulation

## Overview

This project demonstrates autonomous mobile robot mapping and navigation using ROS2.  
The robot builds a map of the environment using SLAM and then navigates autonomously using Navigation2.

The system uses LiDAR and odometry data for mapping and localization.  
Simulation is performed in Gazebo and visualization is done using RViz2.

---

## Technologies Used

- ROS2 (Humble / Jazzy)
- Gazebo Simulator
- SLAM Toolbox
- Navigation2
- RViz2

---

## Project Structure

src/
 ├── bot_nav
 ├── bot_slam
 ├── my_diff
 └── samplebot_description

---

## How to Run

Run each command in a separate terminal.

---

## 1. Launch Robot and RViz2
ros2 launch samplebot_description samplebot.launch.py use_sim_time:=True
This launches the robot model in Gazebo and opens RViz2.

---

## 2. Start SLAM (Mapping)
ros2 launch bot_slam online_async_launch.py
This starts SLAM Toolbox and creates a map using LiDAR and odometry.

---

## 3. Manual Teleoperation
ros2 run teleop_twist_keyboard teleop_twist_keyboard
Use keyboard to move the robot and explore the environment.

---

## 4. Save the Map
ros2 run nav2_map_server map_saver_cli -f map
This saves the generated map as:
- map.yaml
- map.pgm

---

## Important Rule

Stop SLAM before starting navigation:
Ctrl + C
---

## 5. Start Localization
ros2 launch bot_nav localization_launch.py map:=/absolute/path/to/map.yaml use_sim_time:=True
This loads the saved map and starts AMCL localization.  
Use "2D Pose Estimate" in RViz2 to set the robot's initial position.

---

## 6. Start Navigation

ros2 launch bot_nav navigation_launch.py
Use "2D Nav Goal" in RViz2 to send a target.  
The robot will automatically plan a path and navigate to the goal.

---

## Additional Commands (Hardware / Extended Setup)

### Start LiDAR Sensor
ros2 launch squarobot_lidar lidar.launch.py
Publishes laser scan data to /scan topic.

---

### Start Motor Controller
Starts motor control and publishes odometry data to /odom.

---

### Launch Robot URDF in RViz2
ros2 launch squarobot_urdf squaro.launch.py
Loads robot model and visualizes sensors in RViz2.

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

Switch branch:git checkout jazz
---

## Output

- Real-time map generation using SLAM  
- Robot localization using AMCL  
- Autonomous navigation using Navigation2  

---

## Author 
   robotry 
