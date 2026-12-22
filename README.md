<p align="center">
  <img src="docs/images/squarobot_real.jpg" alt="Squarobot: two drive wheels, ball caster, Raspberry Pi 5 and a 360° LiDAR" width="320"/>
</p>

<h1 align="center">Squarobot</h1>

<p align="center">
  A small, affordable ROS 2 robot for learning mapping, localization and autonomous navigation,<br/>
  in simulation and on a real robot, with the same commands.<br/>
  Made by <a href="https://robotry.in">robotry</a>.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/ROS_2-Humble_|_Jazzy-22314E?logo=ros" alt="ROS 2 Humble and Jazzy"/>
  <img src="https://img.shields.io/badge/Nav2-ready-2ea44f" alt="Nav2 ready"/>
  <img src="https://img.shields.io/badge/License-Apache_2.0-blue" alt="Apache 2.0"/>
</p>

---

## 📖 Manual

Step-by-step guide with commands for setup, SLAM, navigation, simulation and examples: **[robotry-ai.github.io/Squarobot](https://robotry-ai.github.io/Squarobot/)**

Its source lives in [`docs/`](docs/) on this branch. Fixes are welcome as pull requests.

---

## Pick your branch

The code lives in one branch per ROS 2 version. This `main` branch is only the front page.

| Branch | ROS 2 | Ubuntu | Simulator | Use it if… |
|---|---|---|---|---|
| [**`humble`**](https://github.com/robotry-ai/Squarobot/tree/humble) | Humble | 22.04 | Gazebo Classic 11 | You have a real Squarobot, or you're on Ubuntu 22.04 |
| [**`jazzy`**](https://github.com/robotry-ai/Squarobot/tree/jazzy) | Jazzy | 24.04 | Gazebo Harmonic | You're on Ubuntu 24.04 and want the newest ROS 2 |
| [**`gesture`**](https://github.com/robotry-ai/Squarobot/tree/gesture) | Humble | 22.04 | Gazebo Classic 11 | You want everything in `humble` plus driving with hand gestures on a webcam |

```bash
mkdir -p ~/squarobot_ws/src && cd ~/squarobot_ws/src
git clone -b humble https://github.com/robotry-ai/Squarobot.git squarobot   # or -b jazzy / -b gesture
```

Then follow the README on that branch. It takes you from install to driving, mapping and navigating.

> No ROS 2 machine yet? [Drive Squarobot in your browser](https://robotry.in/playground/mobile/) first, with LiDAR mapping and autopilot. Nothing to install.

---

## What you can do with it

| Simulate | Map | Navigate |
|---|---|---|
| <img src="docs/images/sim_gazebo.jpg" width="260"/> | <img src="docs/images/slam_mapping.jpg" width="260"/> | <img src="docs/images/navigation.jpg" width="260"/> |
| Gazebo world, ready-made arena and map | SLAM Toolbox or Cartographer | Nav2: click a goal or send waypoints from Python |

<p align="center">
  <img src="docs/images/nav2_demo.gif" width="480" alt="Squarobot driving itself to goals with Nav2"/><br/>
  <sub>Nav2 sending Squarobot to goals in simulation (sped up 2×)</sub>
</p>

### On the real robot

| Mapping a room with SLAM Toolbox | Driving itself to a goal with Nav2 |
|---|---|
| <img src="docs/images/real_slam.gif" width="400" alt="Real Squarobot mapping a room"/> | <img src="docs/images/real_nav.gif" width="400" alt="Real Squarobot navigating to a goal"/> |

<sub>Recorded on a real Squarobot, with RViz2 running on its Raspberry Pi 5. Mapping sped up 6×, navigation 3×.</sub>

- **Same commands everywhere.** `/cmd_vel` in, `/odom` and `/scan` out, on the simulator and the real robot.
- **Beginner examples.** Four short Python programs: drive a square, avoid obstacles, go to a goal, patrol waypoints.
- **Gesture control.** Show your hand to a webcam and the robot follows (`gesture` branch).
- **Open packages.** URDF, Gazebo worlds, SLAM and Nav2 configs, launch files and examples, all Apache 2.0.

---

## The robot

| | |
|---|---|
| Drive | Differential, 2 wheels with encoders + front caster |
| Size | 17 × 23 × 21 cm (L × W × H) |
| LiDAR | 360° laser scanner, up to 8 m |
| Speed | up to 0.18 m/s, 1.0 rad/s |
| Computer | Raspberry Pi 5 + motor microcontroller |
| Software | ROS 2 Humble or Jazzy, SLAM Toolbox, Cartographer, Nav2 |

The microcontroller firmware and motor driver come pre-installed on every Squarobot and aren't in this repository. Everything you need to program the robot is in the [hardware interface](https://github.com/robotry-ai/Squarobot/blob/humble/docs/hardware_interface.md).

---

## Who it's for

- **Colleges and labs** that want a real ROS 2 robot for teaching, a class set or a workshop
- **Students** learning ROS 2, SLAM and Nav2 who want a real robot, not just a simulation
- **Final-year and MSc projects** that need a reliable mobile base to build on

## Get a Squarobot

Squarobot is built to order in India and shipped worldwide. You can order a single robot, whether you're a college or a student.

- **Single robot:** order on [robotry.in](https://robotry.in)
- **Bulk orders for a lab:** email team@robotry.in for a quote
- **ROS 2 workshop with Squarobot** for your college: team@robotry.in

---

## Contributing

Found a step that didn't work, or want to add an example or a world? See [CONTRIBUTING.md](CONTRIBUTING.md). Send pull requests to the ROS 2 branch you worked on, not to `main`.

## License

The ROS 2 packages are released under the [Apache License 2.0](LICENSE). The microcontroller firmware and the motor driver are not part of this repository.
