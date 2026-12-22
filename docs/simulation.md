# Simulation

Everything in this manual also works in Gazebo, with no robot. Simulation commands add `use_sim_time:=true`.

## Start Gazebo

=== "Humble"

    ```bash
    ros2 launch squarobot_gazebo simulation.launch.py
    ```

    Gazebo Classic 11.

=== "Jazzy"

    ```bash
    ros2 launch squarobot_gazebo simulation.launch.py
    ```

    Gazebo Harmonic.

    ![Squarobot in the arena in Gazebo Harmonic](images/sim_gazebo.jpg)

| Option | What it does |
|---|---|
| `world:=large_room` | A bigger room |
| `gui:=false` | No Gazebo window. Use this on a slow laptop, and watch in RViz2 |
| `x:=1.5 y:=-0.8 yaw:=1.57` | Start somewhere else (metres, radians) |

## Check that it works

In another terminal:

```bash
ros2 topic list                # you should see /cmd_vel, /odom, /scan and /tf
ros2 topic hz /scan            # how many laser scans arrive per second
ros2 topic echo /odom --once   # where the robot thinks it is
```

## Drive

```bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard
```

Or send one speed without the keyboard. The robot keeps this speed until you send zero:

```bash
ros2 topic pub --once /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.1}, angular: {z: 0.3}}"
ros2 topic pub --once /cmd_vel geometry_msgs/msg/Twist "{}"
```

## Make a map

```bash
ros2 launch squarobot_slam slam.launch.py use_sim_time:=true
```

![Finished map of the arena in RViz2](images/slam_mapping.jpg)

White is free floor, black is a wall, and grey has not been seen yet. Drive around until no big grey areas are left, then save the map:

```bash
mkdir -p ~/maps
ros2 run nav2_map_server map_saver_cli -f ~/maps/my_arena --ros-args -p save_map_timeout:=10.0
```

You should see `Map saved successfully`.

## Navigate

Stop SLAM first. A map of the arena is included, so this works straight away:

```bash
ros2 launch squarobot_navigation navigation.launch.py use_sim_time:=true set_initial_pose:=true
```

Click **Nav2 Goal** in RViz2 and pick a spot.

![Squarobot following a Nav2 path around a wall in RViz2](images/navigation.jpg)

The line is the planned path, the red dots are the laser, and the coloured areas are where Nav2 keeps its distance from walls.

Or send the goal from a terminal. This drives to the room on the left:

```bash
ros2 run squarobot_examples go_to_goal --ros-args -p x:=-1.6 -p y:=-0.3
```

More programs to try are in [Examples](examples.md).

## Make your own world

`squarobot_gazebo/scripts/generate_worlds.py` creates each world **and** its matching map from one list of walls. Add your layout there and run it.
