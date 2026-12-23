<p align="center">
  <img src="docs/images/squarobot_real.jpg" alt="Squarobot, the real robot: two drive wheels, ball caster, Raspberry Pi and 360° LiDAR" width="320"/>
</p>

<h1 align="center">Squarobot</h1>

<p align="center">
  A small ROS 2 mobile robot for learning mapping, localization and autonomous navigation.<br/>
  Made by <a href="https://robotry.in">robotry</a> · <a href="https://robotry.in/playground/mobile/">Drive it in your browser</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/ROS_2-Humble-22314E?logo=ros" alt="ROS 2 Humble"/>
  <img src="https://img.shields.io/badge/Ubuntu-22.04-E95420?logo=ubuntu&logoColor=white" alt="Ubuntu 22.04"/>
  <img src="https://img.shields.io/badge/Gazebo-Classic_11-orange" alt="Gazebo Classic"/>
  <img src="https://img.shields.io/badge/License-Apache_2.0-blue" alt="Apache 2.0"/>
</p>

> 📖 **Step-by-step manual** (setup, SLAM, navigation, simulation, FAQ): **[robotry-ai.github.io/Squarobot](https://robotry-ai.github.io/Squarobot/)**


<p align="center">
  <a href="#branches">Branches</a> •
  <a href="#1-install">Install</a> •
  <a href="#2-simulation">Simulation</a> •
  <a href="#3-real-robot">Real robot</a> •
  <a href="#4-examples">Examples</a> •
  <a href="#5-gesture-control">Gesture control</a> •
  <a href="#packages">Packages</a> •
  <a href="#troubleshooting">Troubleshooting</a>
</p>

---

## Branches

| Branch | ROS 2 | Ubuntu | Simulator | Notes |
|---|---|---|---|---|
| `humble` | Humble | 22.04 | Gazebo Classic 11 | Recommended for the robot |
| `jazzy` | Jazzy | 24.04 | Gazebo Harmonic | New Gazebo |
| **`gesture`** (this one) | Humble | 22.04 | Gazebo Classic 11 | Everything in `humble`, plus hand-gesture control with a webcam |

Clone the branch that matches your ROS 2 version with `-b <branch>`.

## What you can do

- **Simulate** Squarobot in Gazebo with a ready-made arena and map
- **Map** a room with SLAM Toolbox or Cartographer
- **Navigate** autonomously with Nav2: click a goal, or send waypoints from Python
- **Program** your own behaviours: four short examples to start from
- Run the **same commands** on the simulator and on the real robot

| Simulation | Mapping | Navigation |
|---|---|---|
| <img src="docs/images/sim_gazebo.jpg" width="260"/> | <img src="docs/images/slam_mapping.jpg" width="260"/> | <img src="docs/images/navigation.jpg" width="260"/> |

<p align="center">
  <img src="docs/images/nav2_demo.gif" width="480" alt="Squarobot driving itself to goals with Nav2"/><br/>
  <sub>Nav2 sending Squarobot to goals in simulation (sped up 2×)</sub>
</p>

### On the real robot

| Mapping a room with SLAM Toolbox | Driving itself to a goal with Nav2 |
|---|---|
| <img src="docs/images/real_slam.gif" width="400" alt="Real Squarobot mapping a room"/> | <img src="docs/images/real_nav.gif" width="400" alt="Real Squarobot navigating to a goal"/> |

<sub>Recorded on a real Squarobot, with RViz2 running on its Raspberry Pi 5. Mapping sped up 6×, navigation 3×.</sub>

---

## 1. Install

> No ROS 2 machine yet? You can [drive Squarobot in your browser](https://robotry.in/playground/mobile/) first, with LiDAR mapping and autopilot. Nothing to install.

You need Ubuntu 22.04 with [ROS 2 Humble](https://docs.ros.org/en/humble/Installation/Ubuntu-Install-Debs.html) (Desktop).

```bash
sudo apt update
sudo apt install -y python3-colcon-common-extensions python3-rosdep python3-vcstool git

mkdir -p ~/squarobot_ws/src && cd ~/squarobot_ws/src
git clone -b gesture https://github.com/robotry-ai/Squarobot.git squarobot

cd ~/squarobot_ws
sudo rosdep init 2>/dev/null; rosdep update
rosdep install --from-paths src --ignore-src -y

colcon build --symlink-install
echo "source ~/squarobot_ws/install/setup.bash" >> ~/.bashrc
source ~/.bashrc
```

Check it worked: `ros2 launch squarobot_description display.launch.py` should open RViz2 with the robot.

<p align="center"><img src="docs/images/robot_model.jpg" width="560" alt="Squarobot model and its frames in RViz2"/></p>

Move the sliders in the small window to turn the wheels. Close it with `Ctrl+C` before you go on.

---

## 2. Simulation

Every step below uses its own terminal. Simulation commands use `use_sim_time:=true`.

> The simulation pictures were taken on the `jazzy` branch. The arena, map and commands are the same here, but Gazebo Classic and RViz2 on Humble look a little different.

### 2.1 Start Gazebo

```bash
ros2 launch squarobot_gazebo simulation.launch.py
```

<p align="center"><img src="docs/images/sim_gazebo.jpg" width="640" alt="Squarobot in the arena in Gazebo"/></p>

| Option | What it does |
|---|---|
| `world:=large_room` | A bigger room |
| `gui:=false` | No Gazebo window. Use this on a slow laptop, and watch in RViz2 |
| `x:=1.5 y:=-0.8 yaw:=1.57` | Start somewhere else (metres, radians) |

Check that the robot is alive, in another terminal:

```bash
ros2 topic list                # you should see /cmd_vel, /odom, /scan and /tf
ros2 topic hz /scan            # how many laser scans arrive per second
ros2 topic echo /odom --once   # where the robot thinks it is
```

<p align="center"><img src="docs/images/robot_in_gazebo.jpg" width="440" alt="Close-up of Squarobot in Gazebo"/></p>

### 2.2 Drive with the keyboard

```bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard
```

Keep this terminal focused. `i` forward, `j`/`l` turn, `,` back, `k` stop. Squarobot's top speed is 0.18 m/s, so press `z` a few times to slow down.

Or send one speed without the keyboard. The robot keeps this speed until you send zero:

```bash
ros2 topic pub --once /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.1}, angular: {z: 0.3}}"
ros2 topic pub --once /cmd_vel geometry_msgs/msg/Twist "{}"
```

### 2.3 Make a map

```bash
ros2 launch squarobot_slam slam.launch.py use_sim_time:=true
```

<p align="center"><img src="docs/images/slam_mapping.jpg" width="640" alt="Finished SLAM Toolbox map of the arena in RViz2"/></p>

White is free floor, black is a wall, and grey has not been seen yet. Drive slowly around the whole room until no big grey areas are left, then save the map:

```bash
mkdir -p ~/maps
ros2 run nav2_map_server map_saver_cli -f ~/maps/my_arena --ros-args -p save_map_timeout:=10.0
```

You should see `Map saved successfully`, and two new files: `my_arena.pgm` (the picture) and `my_arena.yaml` (its size and position). The longer timeout matters: with the default of 2 seconds, saving can fail on a busy laptop.

Prefer Cartographer? `ros2 launch squarobot_slam cartographer.launch.py use_sim_time:=true`

### 2.4 Navigate

Stop SLAM (Ctrl+C) first. A map of the arena is already included, so this works straight away:

```bash
ros2 launch squarobot_navigation navigation.launch.py use_sim_time:=true set_initial_pose:=true
```

Wait until **Navigation** and **Localization** both say `active` in RViz2. Then click **Nav2 Goal**, click a free spot, and drag in the direction the robot should face.

<p align="center"><img src="docs/images/navigation.jpg" width="640" alt="Squarobot following a Nav2 path around a wall in RViz2"/></p>

The line is the planned path, the red dots are the laser, and the coloured areas are where Nav2 keeps its distance from walls.

Prefer the terminal? This drives to the room on the left:

```bash
ros2 run squarobot_examples go_to_goal --ros-args -p x:=-1.6 -p y:=-0.3
```

- Use your own map: add `map:=$HOME/maps/my_arena.yaml`
- Map and navigate at the same time: add `slam:=True` (no map needed)
- Without `set_initial_pose:=true`, click **2D Pose Estimate** first to tell the robot where it is

---

## 3. Real robot

Squarobot has a Raspberry Pi 5 onboard. Its motor and odometry driver comes pre-installed. The ROS 2 interface is described in [docs/hardware_interface.md](docs/hardware_interface.md).

### 3.1 One-time setup on the robot

Install the workspace as in [Install](#1-install), then add the LiDAR driver:

```bash
# YDLiDAR SDK (system library)
cd ~ && git clone https://github.com/YDLIDAR/YDLidar-SDK.git
cd YDLidar-SDK && mkdir -p build && cd build && cmake .. && make -j2 && sudo make install

# YDLiDAR ROS 2 driver
cd ~/squarobot_ws/src && vcs import < squarobot/squarobot.repos
cd ~/squarobot_ws && colcon build --symlink-install
```

Give your user access to the serial ports, then log out and in again:

```bash
sudo usermod -aG dialout $USER
```

### 3.2 Network

The robot and your laptop must be on the same Wi-Fi and use the same domain ID. Add this to `~/.bashrc` on **both**:

```bash
export ROS_DOMAIN_ID=30   # any number from 0 to 101, the same on both machines
```

### 3.3 Run

On the robot:

```bash
ros2 launch squarobot_bringup robot.launch.py
```

If the LiDAR is not on `/dev/ttyUSB0`, add `lidar_port:=/dev/ttyUSB1` (check with `ls /dev/ttyUSB*`).

On your laptop, use the same commands as in simulation **without** `use_sim_time`:

```bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard
ros2 launch squarobot_slam slam.launch.py
ros2 launch squarobot_navigation navigation.launch.py map:=$HOME/maps/my_room.yaml
```

To just watch the robot: `ros2 launch squarobot_bringup rviz.launch.py`

---

## 4. Examples

Small Python programs in `squarobot_examples`, each under 100 lines. They work in simulation and on the robot.

| Command | What it does | What you learn |
|---|---|---|
| `ros2 run squarobot_examples drive_square` | Drives a square using odometry | Feedback control, `/odom`, quaternions |
| `ros2 run squarobot_examples obstacle_avoidance` | Wanders and steers away from walls | Reading `/scan`, reactive control |
| `ros2 run squarobot_examples go_to_goal` | Drives to one place on the map (start navigation first) | Sending a Nav2 goal, feedback and result |
| `ros2 run squarobot_examples patrol` | Visits waypoints in a loop (start navigation first) | The Nav2 Python API |

Change their behaviour with parameters, for example:

```bash
ros2 run squarobot_examples drive_square --ros-args -p side:=1.0 -p laps:=2
ros2 run squarobot_examples obstacle_avoidance --ros-args -p stop_distance:=0.5
ros2 run squarobot_examples go_to_goal --ros-args -p x:=0.0 -p y:=0.0 -p yaw:=1.57
ros2 run squarobot_examples patrol --ros-args -p loops:=2
```

`obstacle_avoidance`, and `patrol` without `loops`, run until you press `Ctrl+C`.

---

## 5. Gesture control

Drive Squarobot by showing your hand to a webcam. MediaPipe finds 21 points on your hand, the node counts raised fingers, and publishes `/cmd_vel`.

Install MediaPipe once (on Ubuntu 22.04):

```bash
pip3 install --user -r ~/squarobot_ws/src/squarobot/squarobot_gesture/requirements.txt
```

Simulation and gesture control together:

```bash
ros2 launch squarobot_gesture gesture_sim.launch.py            # add slam:=true to map while you drive
```

Or on its own, for the real robot or a simulation that is already running:

```bash
ros2 run squarobot_gesture gesture_teleop
```

The first run downloads the hand model (about 8 MB) to `~/.cache/squarobot_gesture/`.

| Hand | Robot |
|---|---|
| ☝️ Index finger up | Forward |
| ✌️ Two fingers | Turn left |
| 🤟 Three fingers (index, middle, ring) | Turn right |
| 🖖 Four fingers, thumb folded | Backward |
| ✋ Open hand, ✊ fist, or no hand | Stop |

Safety built in: a gesture must be held for 3 frames before the robot reacts, stopping is immediate, speed ramps up smoothly, and the robot stops if your hand leaves the camera for more than half a second.

| Parameter | Default | Meaning |
|---|---|---|
| `camera` | `0` | Webcam index (`ls /dev/video*`) |
| `max_linear` | `0.15` | Forward/backward speed, m/s |
| `max_angular` | `0.8` | Turning speed, rad/s |
| `confirm_frames` | `3` | Frames a gesture must be held |
| `hand_timeout` | `0.5` | Seconds without a hand before stopping |
| `show_window` | `true` | Show the camera window (press `q` to quit) |

Example: `ros2 run squarobot_gesture gesture_teleop --ros-args -p camera:=1 -p max_linear:=0.1`

---

## Packages

| Package | Contents |
|---|---|
| `squarobot` | Metapackage that installs everything |
| `squarobot_description` | URDF/xacro, meshes, RViz2 model view |
| `squarobot_gazebo` | Gazebo worlds and simulation launch |
| `squarobot_bringup` | Real-robot launch (URDF, LiDAR, base driver), LiDAR config, RViz2 view |
| `squarobot_slam` | SLAM Toolbox and Cartographer configs and launch |
| `squarobot_navigation` | Nav2 parameters, maps, navigation launch |
| `squarobot_examples` | Python examples |
| `squarobot_gesture` | Webcam hand-gesture driving (MediaPipe + OpenCV) |

### Robot at a glance

| | |
|---|---|
| Drive | Differential, 2 wheels + front caster |
| Size | 17 × 23 × 21 cm (L × W × H, with wheels and LiDAR) |
| LiDAR | 360° laser scanner, up to 8 m |
| Wheels | 70 mm diameter, 208.6 mm apart (centre to centre) |
| Speed | up to 0.18 m/s, 1.0 rad/s |
| Computer | Raspberry Pi 5 + motor microcontroller |

### Frames and topics

```
odom ─► base_link ─┬─► left_wheel_link
                   ├─► right_wheel_link
                   ├─► caster_link
                   └─► laser_frame
```

`/cmd_vel` in, `/odom` and `/scan` out, on both the simulator and the robot.

### Worlds and maps

`squarobot_gazebo/scripts/generate_worlds.py` creates each world **and** its matching map from one list of walls. Add your own layout there and run:

```bash
python3 squarobot_gazebo/scripts/generate_worlds.py --format classic
```

---

## Troubleshooting

| Problem | Fix |
|---|---|
| Gazebo hangs on first start | It is downloading models. Wait, or check your internet connection. |
| `Address already in use` from Gazebo | An old Gazebo is still running: `pkill -9 gzserver; pkill -9 gzclient` |
| Robot not shown in RViz2 | Set Fixed Frame to `map` (navigation) or `odom` (teleop). |
| `Failed to spin map subscription` when saving a map | SLAM must still be running. Add `--ros-args -p save_map_timeout:=10.0` to the command. |
| Robot jumps around, or `Detected jump back in time` | Two simulations are running. Stop everything, then start one again. |
| Navigation does nothing | Set the start pose with **2D Pose Estimate**, or use `set_initial_pose:=true` in simulation. |
| Laptop cannot see robot topics | Same Wi-Fi, same `ROS_DOMAIN_ID`, and check `ros2 topic list` on both. |
| LiDAR not found | `ls /dev/ttyUSB*`, pass `lidar_port:=…`, and add your user to `dialout`. |
| Scan is mirrored or rotated in RViz2 | Change `inverted` / `reversion` in the LiDAR config file in `squarobot_bringup/config/`. |

---

## Contributing

Found a step that didn't work, or want to add an example? See [CONTRIBUTING.md](CONTRIBUTING.md). Issues and pull requests are welcome.

---

## License

The ROS 2 packages in this repository are released under the [Apache License 2.0](LICENSE). Parameter files adapted from [Nav2](https://github.com/ros-navigation/navigation2), [SLAM Toolbox](https://github.com/SteveMacenski/slam_toolbox) and [Cartographer](https://github.com/cartographer-project/cartographer_ros) keep their original credits.

The Squarobot firmware and motor driver are not part of this repository; see [docs/hardware_interface.md](docs/hardware_interface.md).

## Credits

Gesture control started in [Squarobot_GestureControl](https://github.com/robotry-ai/Squarobot_GestureControl), by [Sukshit Naik](https://github.com/SukshitNaik) and [Swarup Jadhav](https://github.com/swarup624).

## Get a Squarobot

Squarobot is built to order in India and shipped worldwide. Colleges and students can order a single robot on [robotry.in](https://robotry.in). For bulk orders for a lab, or a ROS 2 workshop with Squarobot at your college, email team@robotry.in.
