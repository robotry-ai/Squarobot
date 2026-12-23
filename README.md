> [!IMPORTANT]
> **This is the old version of Squarobot, kept for reference.** Please use the new branches, with updated code, pictures and step-by-step commands:
> [`humble`](https://github.com/robotry-ai/Squarobot/tree/humble) (ROS 2 Humble, Ubuntu 22.04) · [`jazzy`](https://github.com/robotry-ai/Squarobot/tree/jazzy) (ROS 2 Jazzy, Ubuntu 24.04) · [Manual](https://robotry-ai.github.io/Squarobot/)

<p align="center">
  <img src="WhatsApp Image 2026-04-27 at 5.55.15 PM.jpeg" width="100%">
</p>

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

| Technology | Description |
|---|---|
| ROS2 Humble / Jazzy | Robotics middleware framework |
| Gazebo | 3D robotics simulation environment |
| SLAM Toolbox | Real-time mapping and localization |
| Navigation2 (Nav2) | Autonomous navigation stack |
| RViz2 | Robot visualization and debugging |
| Teleop Twist Keyboard | Manual robot control |

---

## ROS2 Packages Installation

```bash
sudo apt update
sudo apt install ros-humble-navigation2
sudo apt install ros-humble-nav2-bringup
sudo apt install ros-humble-slam-toolbox
sudo apt install ros-humble-teleop-twist-keyboard
```

---

## Repository Structure

The project follows a modular ROS2 workspace design.

```plaintext
squarobot/
├── squarobot_gazebo/        # Gazebo simulation worlds and launch files
├── squarobot_urdf/          # Robot description (URDF/Xacro, meshes)
├── squarobot_lidar/         # LiDAR integration and sensor launch files
├── squarobot_slam/          # SLAM Toolbox configuration and mapping
├── squarobot_nav/           # Navigation2 configuration and launch files
└── ydlidar_ros2_driver/     # YDLiDAR ROS2 driver
```

---

## Workspace Setup

### Create workspace and packages

```bash
mkdir -p ~/squarobot/src
cd ~/squarobot/src

ros2 pkg create squarobot_urdf --build-type ament_cmake
ros2 pkg create squarobot_gazebo --build-type ament_cmake
ros2 pkg create squarobot_slam --build-type ament_cmake
ros2 pkg create squarobot_nav --build-type ament_cmake
ros2 pkg create squarobot_lidar --build-type ament_cmake
```

### Create folder structure inside each package

```bash
mkdir -p ~/squarobot/src/squarobot_urdf/{urdf,meshes,launch,config}
mkdir -p ~/squarobot/src/squarobot_gazebo/{launch,worlds,config}
mkdir -p ~/squarobot/src/squarobot_slam/{launch,config}
mkdir -p ~/squarobot/src/squarobot_nav/{launch,config,maps}
mkdir -p ~/squarobot/src/squarobot_lidar/{launch,config}
```

### Build the workspace

```bash
cd ~/squarobot
colcon build
source install/setup.bash
```

### Auto-source every terminal (add to .bashrc)

```bash
echo "source ~/squarobot/install/setup.bash" >> ~/.bashrc
source ~/.bashrc
```

### Verify all packages are found

```bash
ros2 pkg list | grep squaro
```

Expected output:
```
squarobot_gazebo
squarobot_lidar
squarobot_nav
squarobot_slam
squarobot_urdf
```

---

## How to Run

Open multiple terminals and run the following commands step by step.

> **Before launching:** Kill any leftover Gazebo processes to avoid conflicts.
> ```bash
> pkill -f gazebo; pkill -f gzserver; pkill -f gzclient
> ```

---

### 1. Launch Robot Model in RViz2

```bash
ros2 launch squarobot_urdf squaro.launch.py
```

Loads the robot URDF model and visualizes it in RViz2. Use this to verify the robot description is correct before simulation.

---

### 2. Launch Robot in Gazebo

```bash
ros2 launch squarobot_gazebo gazebo.launch.py use_sim_time:=True
```

Spawns the robot in the Gazebo simulation environment. Wait until you see:
```
[spawn_entity.py]: Spawn status: SpawnEntity: Successfully spawned entity [squarobot]
```

---

### 3. Start SLAM (Mapping)

```bash
ros2 launch squarobot_slam cartographer.launch.py use_sim_time:=True
```

This starts SLAM Toolbox and generates a real-time map using LiDAR and odometry.

In RViz2, set **Fixed Frame** to `map` and add:
- **Map** display → `/map` topic
- **LaserScan** display → `/scan` topic

---

### 4. Manual Teleoperation

```bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard
```

Click inside the terminal to give it focus, then use these keys:

| Key | Action |
|---|---|
| `i` | Move forward |
| `,` | Move backward |
| `j` | Turn left |
| `l` | Turn right |
| `k` | Stop |

Drive the robot around the environment until the full map is visible in RViz2.

---

### 5. Save the Map

> **Important:** Save the map **while SLAM is still running**. Do not stop SLAM before saving.

```bash
ros2 run nav2_map_server map_saver_cli -f ~/squarobot/map
```

This saves the generated map as:
- `map.yaml` — map metadata
- `map.pgm` — map image

After saving, stop SLAM:
```
Ctrl + C  (in the SLAM terminal)
```

---

### 6. Start Localization

```bash
ros2 launch squarobot_nav localization_launch.py map:=/home/<your_username>/squarobot/map.yaml use_sim_time:=True
```

This loads the saved map and starts AMCL localization.

In RViz2:
1. Click **2D Pose Estimate** in the toolbar
2. Click on the map where the robot actually is
3. Drag to set the direction the robot is facing

---

### 7. Start Navigation

```bash
ros2 launch squarobot_nav navigation_launch.py use_sim_time:=True
```

In RViz2:
1. Click **2D Nav Goal** in the toolbar
2. Click the destination on the map
3. The robot will automatically plan and navigate to the target

---

## Reusing an Existing Map (Skip SLAM)

If you already have a saved map, skip steps 3–5 and go directly to localization:

```bash
# Terminal 1 — Gazebo
ros2 launch squarobot_gazebo gazebo.launch.py use_sim_time:=True

# Terminal 2 — Localization
ros2 launch squarobot_nav localization_launch.py map:=/home/<your_username>/squarobot/map.yaml use_sim_time:=True

# Terminal 3 — Navigation
ros2 launch squarobot_nav navigation_launch.py use_sim_time:=True
```

---

## Additional Commands (Hardware / Extended Setup)

### Start LiDAR Sensor

```bash
ros2 launch squarobot_lidar lidar.launch.py
```

Publishes laser scan data to the `/scan` topic.

### Start Motor Controller

```bash
ros2 run squarobot_hardware odom_reset
```

Initializes motor control and publishes odometry data to `/odom`.

---

## Common Issues and Fixes

| Problem | Fix |
|---|---|
| `package not found` | Run `source ~/squarobot/install/setup.bash` |
| `Address already in use` | Run `pkill -f gazebo && pkill -f gzserver` |
| Map not building in RViz2 | Set **Fixed Frame** to `map` in RViz2 |
| Robot appears in wrong location | Click **2D Pose Estimate** and reset position on map |
| Map saver fails | Make sure SLAM is still running before saving |
| Localization not working | Always set **2D Pose Estimate** before sending a Nav Goal |
| CMakeLists.txt build error | Ensure folder names in `install(DIRECTORY ...)` match folders on disk |

---

## Applications

This project demonstrates core concepts and technologies used in real-world robotics systems:

- Autonomous mobile robots for warehouse and logistics automation
- Service robots for indoor navigation and assistance
- Industrial AGVs (Automated Guided Vehicles)
- Inspection and surveillance robots
- Robotics research and academic experimentation

---

## Future Improvements

- Integration with real robot hardware
- Advanced obstacle avoidance and dynamic replanning
- Multi-robot coordination and navigation
- Sensor fusion with camera and depth sensors
- Path optimization and performance tuning
- Integration with perception and AI-based modules

---

## Output

- Real-time map generation using SLAM
- Robot localization using AMCL
- Autonomous navigation using Navigation2

---

## Author

Robotry
