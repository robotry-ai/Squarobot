# Squarobot hardware interface

The ROS 2 packages in this repository are open source. The ESP32 firmware and
the motor/odometry driver (`squarobot_hardware`) are Robotry's own and ship
pre-installed on every Squarobot. You do not need their source code to build on
the robot: everything you need is the interface below.

## System overview

```
 Laptop (optional)              Onboard computer (Raspberry Pi)               ESP32
 ─────────────────              ──────────────────────────────                ─────
 RViz2, SLAM, Nav2   ◄── Wi-Fi ──► robot.launch.py                            motor PWM
 your own nodes                    ├─ robot_state_publisher                   wheel encoders
                                   ├─ ydlidar_ros2_driver  ── USB ── X2 LiDAR
                                   └─ squarobot_hardware  ── USB serial ───►  firmware
```

Both computers must use the same `ROS_DOMAIN_ID` and be on the same network.

## Topics

| Topic | Type | Direction | Notes |
|---|---|---|---|
| `/cmd_vel` | `geometry_msgs/msg/Twist` | in | `linear.x` (m/s) and `angular.z` (rad/s). Other fields are ignored. |
| `/odom` | `nav_msgs/msg/Odometry` | out | Wheel odometry. `frame_id: odom`, `child_frame_id: base_link`. |
| `/tf` | `odom → base_link` | out | Published by the base driver. |
| `/scan` | `sensor_msgs/msg/LaserScan` | out | YDLiDAR X2, `frame_id: laser_frame`, 0.12 to 8 m. |
| `/robot_description`, `/tf_static` | | out | From `robot_state_publisher` (this repository). |

## Frames

`odom → base_link → {left_wheel_link, right_wheel_link, caster_link, laser_frame}`

`base_link` is on the ground, midway between the two drive wheels: the point
the robot turns about. This is where wheel odometry is measured, so the URDF,
the odometry and Nav2 all agree.

## Limits

| | Value |
|---|---|
| Max linear speed | 0.18 m/s |
| Max angular speed | 1.0 rad/s |
| Wheel radius | 0.035 m |
| Wheel separation (centre to centre) | 0.1838 m |

These are the values used by the simulation and the Nav2 configuration.
Publish commands continuously (10 Hz or faster), as teleop and Nav2 already
do, and send a zero `Twist` when you want the robot to stop.

## Writing your own controller

Anything that publishes `geometry_msgs/msg/Twist` on `/cmd_vel` can drive
Squarobot, on the real robot or in simulation, with no code changes. See
`squarobot_examples` for three small examples.

## Firmware updates

Firmware updates are provided by Robotry. Email team@robotry.in with your
robot's serial number.
