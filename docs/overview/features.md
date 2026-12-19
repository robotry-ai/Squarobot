# Features

Squarobot is a differential-drive robot with a 360° LiDAR, a Raspberry Pi 5 running ROS 2, and a microcontroller that handles the motors in real time.

## What you can do with it

- **Map a room** with SLAM Toolbox or Cartographer, live in RViz2
- **Navigate autonomously** with Nav2: click a goal, or send waypoints from Python
- **Run the same code in simulation and on the robot.** `/cmd_vel` in, `/odom` and `/scan` out, everywhere
- **Program your own behaviours** starting from short Python examples
- **Drive with hand gestures** on a webcam (gesture branch)

## Recorded on a real Squarobot

=== "Mapping"

    <video autoplay muted loop playsinline preload="metadata" poster="../../media/squarobot_slam_poster.jpg"><source src="../../media/squarobot_slam.mp4" type="video/mp4"></video>

    SLAM Toolbox building a map while driving with the keyboard (6× speed).

=== "Navigation"

    <video autoplay muted loop playsinline preload="metadata" poster="../../media/squarobot_nav_poster.jpg"><source src="../../media/squarobot_nav.mp4" type="video/mp4"></video>

    Nav2 driving the robot to a goal on that map (3× speed).

## Who it's for

- **Colleges and labs** teaching ROS 2, SLAM and navigation on real hardware
- **Workshops** for students (SDP) and faculty (FDP)
- **Final-year and MSc projects** that need a dependable mobile base
