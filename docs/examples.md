# Python examples

Short Python programs in `squarobot_examples`, each under 100 lines. They work in simulation and on the robot.

| Command | What it does | What you learn |
|---|---|---|
| `ros2 run squarobot_examples drive_square` | Drives a square using odometry | Feedback control, `/odom`, quaternions |
| `ros2 run squarobot_examples obstacle_avoidance` | Wanders and steers away from walls | Reading `/scan`, reactive control |
| `ros2 run squarobot_examples go_to_goal` | Drives to one place on the map (start navigation first) | Sending a Nav2 goal, feedback and result |
| `ros2 run squarobot_examples patrol` | Visits waypoints in a loop (start navigation first) | The Nav2 Python API |

Change their behaviour with parameters:

```bash
ros2 run squarobot_examples drive_square --ros-args -p side:=1.0 -p laps:=2
ros2 run squarobot_examples obstacle_avoidance --ros-args -p stop_distance:=0.5
ros2 run squarobot_examples go_to_goal --ros-args -p x:=0.0 -p y:=0.0 -p yaw:=1.57
ros2 run squarobot_examples patrol --ros-args -p loops:=2 -p waypoints:="[1.0, 0.0, 0.0, 0.0]"
```

`obstacle_avoidance`, and `patrol` without `loops`, run until you press ++ctrl+c++.

!!! warning "On the real robot"
    The default places in `go_to_goal` and `patrol` belong to the simulated arena. Give your own `x`, `y` or `waypoints`, on free floor in your map.

## Write your own

Anything that publishes a `geometry_msgs/msg/Twist` on `/cmd_vel` drives Squarobot. Start from one of the examples, and see the [hardware interface](reference/hardware-interface.md) for topics and limits.
