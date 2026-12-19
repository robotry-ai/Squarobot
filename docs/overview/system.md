# System architecture

Squarobot splits the work the way industrial mobile robots do: high-level autonomy on a Linux computer, time-critical motor control on a microcontroller.

```
 Laptop (optional)          Raspberry Pi 5 (on the robot)          Microcontroller
 ─────────────────          ─────────────────────────────          ───────────────
 RViz2, SLAM, Nav2  ◄Wi-Fi► robot.launch.py                        motor PID
 your own nodes             ├─ robot_state_publisher               wheel encoders
                            ├─ LiDAR driver ──── USB ── LiDAR      odometry
                            └─ base driver ───── USB serial ─────►
```

| Part | Runs | Publishes / uses |
|---|---|---|
| Laptop | RViz2, SLAM, Nav2, your nodes | Sends `/cmd_vel`, reads `/scan`, `/odom`, `/tf` |
| Raspberry Pi 5 | Ubuntu, ROS 2, LiDAR driver, robot description | `/scan`, `/tf_static`, `/robot_description` |
| Microcontroller | Motor PID, encoders | Odometry, through the base driver: `/odom`, `/tf` |

SLAM and Nav2 can run on the laptop (recommended while learning) or on the robot itself.

The microcontroller firmware and base driver ship pre-installed. Everything you need to program the robot is in the [hardware interface](../reference/hardware-interface.md).
