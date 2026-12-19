# Python examples

Short Python programs in `squarobot_examples`, each under 100 lines. They work in simulation and on the robot.

| Command | What it does | What you learn |
|---|---|---|
| `ros2 run squarobot_examples drive_square` | Drives a square using odometry | Feedback control, `/odom`, quaternions |
| `ros2 run squarobot_examples obstacle_avoidance` | Wanders and steers away from walls | Reading `/scan`, reactive control |
| `ros2 run squarobot_examples patrol` | Visits waypoints in a loop (start navigation first) | The Nav2 Python API |

Change their behaviour with parameters:

```bash
ros2 run squarobot_examples drive_square --ros-args -p side:=1.0 -p laps:=2
```

## Write your own

Anything that publishes a `geometry_msgs/msg/Twist` on `/cmd_vel` drives Squarobot. Start from one of the examples, and see the [hardware interface](reference/hardware-interface.md) for topics and limits.
