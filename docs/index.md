---
hide:
  - navigation
---

# Squarobot Manual

<div class="sq-hero" markdown>
<div markdown>

**Squarobot** is a compact ROS 2 autonomous mobile robot by [robotry](https://robotry.in), built for learning mapping, localisation and navigation on real hardware.

This manual takes you from unboxing to autonomous navigation, on the real robot and in simulation, with ROS 2 **Humble** or **Jazzy**.

[Start the Quick Start :material-arrow-right:](quick-start/index.md){ .md-button .md-button--primary }
[View on GitHub :fontawesome-brands-github:](https://github.com/robotry-ai/Squarobot){ .md-button }

</div>
<img src="images/squarobot_real.jpg" alt="Squarobot ROS 2 mobile robot with 360-degree LiDAR">
</div>

## Squarobot at an FDP session

<video autoplay muted loop playsinline preload="metadata" poster="media/squarobot_fdp_poster.jpg">
  <source src="media/squarobot_fdp.mp4" type="video/mp4">
</video>

## Where to go

<div class="sq-cards" markdown>
<a href="quick-start/"><b>Quick Start</b><span>Set up your PC and the robot, then take your first drive.</span></a>
<a href="slam/"><b>SLAM</b><span>Build a map of a room with SLAM Toolbox or Cartographer.</span></a>
<a href="navigation/"><b>Navigation</b><span>Send the robot to goals on your map with Nav2.</span></a>
<a href="simulation/"><b>Simulation</b><span>Run everything in Gazebo, no robot needed.</span></a>
<a href="examples/"><b>Examples</b><span>Python programs to start your own projects.</span></a>
<a href="reference/hardware-interface/"><b>Hardware interface</b><span>Topics, frames and limits for your own code.</span></a>
</div>

## Pick your ROS 2 version

| Branch | ROS 2 | Ubuntu | Simulator |
|---|---|---|---|
| [`humble`](https://github.com/robotry-ai/Squarobot/tree/humble) | Humble | 22.04 | Gazebo Classic 11 |
| [`jazzy`](https://github.com/robotry-ai/Squarobot/tree/jazzy) | Jazzy | 24.04 | Gazebo Harmonic |
| [`gesture`](https://github.com/robotry-ai/Squarobot/tree/gesture) | Humble | 22.04 | Gazebo Classic 11, plus webcam gesture control |

Most pages have **Humble** and **Jazzy** tabs. Pick one and every page follows your choice.
