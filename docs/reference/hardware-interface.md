# Hardware interface

The ROS 2 packages are open source. The microcontroller firmware and base driver ship pre-installed on every Squarobot. This page is everything you need to program the robot.

## Topics

| Topic | Type | Direction | Notes |
|---|---|---|---|
| `/cmd_vel` | `geometry_msgs/msg/Twist` | in | `linear.x` (m/s) and `angular.z` (rad/s) |
| `/odom` | `nav_msgs/msg/Odometry` | out | Wheel odometry, `odom` → `base_link` |
| `/tf` | `odom → base_link` | out | From the base driver |
| `/scan` | `sensor_msgs/msg/LaserScan` | out | `laser_frame`, 0.12 to 8 m |
| `/robot_description`, `/tf_static` | | out | From `robot_state_publisher` |

## Frames

```
odom ─► base_link ─┬─► left_wheel_link
                   ├─► right_wheel_link
                   ├─► caster_link
                   └─► laser_frame
```

`base_link` is on the ground, midway between the two drive wheels: the point the robot turns about.

## Limits

| | Value |
|---|---|
| Max linear speed | 0.18 m/s |
| Max angular speed | 1.0 rad/s |
| Wheel radius | 0.035 m |
| Wheel separation (centre to centre) | 0.2086 m |

Publish commands continuously (10 Hz or faster), as teleop and Nav2 already do, and send a zero `Twist` to stop.

## Firmware updates

Firmware updates are provided by robotry. Email [team@robotry.in](mailto:team@robotry.in) with your robot's serial number.
