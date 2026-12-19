# Troubleshooting

| Problem | Fix |
|---|---|
| Can't SSH to the robot | Same Wi-Fi? 2.4 GHz network? Wait 3 minutes after power-on, then find the IP with Angry IP Scanner. |
| `REMOTE HOST IDENTIFICATION HAS CHANGED` | `ssh-keygen -R robotry.local` (or the robot's IP), then log in again. |
| Laptop can't see robot topics | Same Wi-Fi, same `ROS_DOMAIN_ID` on both, then check `ros2 topic list` on both. |
| LiDAR not found | `ls /dev/ttyUSB*`, pass `lidar_port:=…`, and make sure your user is in the `dialout` group. |
| Scan is mirrored or rotated in RViz2 | Change `inverted` / `reversion` in the LiDAR config file in `squarobot_bringup/config/`. |
| Robot not shown in RViz2 | Set Fixed Frame to `map` (navigation) or `odom` (teleop). |
| Navigation does nothing | Set the start pose with **2D Pose Estimate** first. |
| Gazebo hangs on first start | It's downloading models. Wait, or check your internet connection. |
| `Address already in use` from Gazebo | An old Gazebo is still running: `pkill -9 gzserver; pkill -9 gzclient` |

Still stuck? [Open an issue](https://github.com/robotry-ai/Squarobot/issues) or email [team@robotry.in](mailto:team@robotry.in).
