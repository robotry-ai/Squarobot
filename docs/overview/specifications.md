# Specifications

## Platform

| | |
|---|---|
| Type | Differential-drive autonomous mobile robot |
| Dimensions (L × W × H) | 17 × 23 × 21 cm |
| Max linear speed | 0.18 m/s |
| Max angular speed | 1.0 rad/s |
| Feedback | Wheel encoders, closed-loop PID |

## Perception

| | |
|---|---|
| LiDAR | 360° laser scanner |
| Range | 0.12 to 8 m |

## Compute

| | |
|---|---|
| Main computer | Raspberry Pi 5 |
| Motor control | Onboard microcontroller |
| Connectivity | Wi-Fi, SSH, ROS 2 over your network |

## Software

| | |
|---|---|
| ROS 2 | Humble (Ubuntu 22.04), Jazzy (Ubuntu 24.04) |
| Mapping | SLAM Toolbox, Cartographer |
| Navigation | Nav2 with AMCL |
| Simulation | Gazebo Classic 11 (Humble), Gazebo Harmonic (Jazzy) |
| Licence | Apache-2.0 for the ROS 2 packages |
