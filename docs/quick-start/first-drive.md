# 3. First drive

## Start the robot

On the robot (over SSH):

```bash
ros2 launch squarobot_bringup robot.launch.py
```

This starts the robot model, the LiDAR and the base driver. If the LiDAR isn't on `/dev/ttyUSB0`, add `lidar_port:=/dev/ttyUSB1` (check with `ls /dev/ttyUSB*`).

## Check the connection

On your laptop:

```bash
ros2 topic list
```

You should see `/scan`, `/odom` and `/cmd_vel`. If not, see [Troubleshooting](../reference/troubleshooting.md).

## Drive with the keyboard

```bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard
```

Keep that terminal focused. ++i++ forward, ++j++ / ++l++ turn, ++comma++ back, ++k++ stop. Squarobot's top speed is 0.18 m/s, so press ++z++ a few times to slow down.

## Watch it in RViz2

```bash
ros2 launch squarobot_bringup rviz.launch.py
```

Next: [build a map](../slam.md).
