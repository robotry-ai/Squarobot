# SLAM

SLAM (Simultaneous Localisation and Mapping) builds a map of a room while working out where the robot is in it.

<video autoplay muted loop playsinline preload="metadata" poster="../media/squarobot_slam_poster.jpg"><source src="../media/squarobot_slam.mp4" type="video/mp4"></video>

## 1. Start the robot

On the robot:

```bash
ros2 launch squarobot_bringup robot.launch.py
```

## 2. Start SLAM

On your laptop, pick one:

=== "SLAM Toolbox"

    ```bash
    ros2 launch squarobot_slam slam.launch.py
    ```

=== "Cartographer"

    ```bash
    ros2 launch squarobot_slam cartographer.launch.py
    ```

## 3. Drive around

```bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard
```

Drive slowly and cover the whole room. Slow turns give the cleanest maps.

## 4. Save the map

```bash
mkdir -p ~/maps
ros2 run nav2_map_server map_saver_cli -f ~/maps/my_room --ros-args -p save_map_timeout:=10.0
```

You should see `Map saved successfully`. The longer timeout matters: with the default of 2 seconds, saving can fail on a busy laptop.

This saves `my_room.yaml` and `my_room.pgm`. You'll use them for [navigation](navigation.md).

!!! tip "In simulation"
    Add `use_sim_time:=true` to the SLAM command. See [Simulation](simulation.md).
