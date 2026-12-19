# Simulation

Everything in this manual also works in Gazebo, with no robot. Simulation commands add `use_sim_time:=true`.

## Start Gazebo

=== "Humble"

    ```bash
    ros2 launch squarobot_gazebo simulation.launch.py
    ```

    Gazebo Classic 11.

=== "Jazzy"

    !!! note "Jazzy"
        The Jazzy packages are being updated. The commands are the same, but small details may still change.

    ```bash
    ros2 launch squarobot_gazebo simulation.launch.py
    ```

    Gazebo Harmonic.

Options: `world:=large_room` (a bigger room), `gui:=false` (no window), `x:=… y:=… yaw:=…` (start pose).

## Drive

```bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard
```

## Make a map

```bash
ros2 launch squarobot_slam slam.launch.py use_sim_time:=true
# drive around, then:
ros2 run nav2_map_server map_saver_cli -f ~/maps/my_arena
```

## Navigate

A map of the arena is included, so this works straight away:

```bash
ros2 launch squarobot_navigation navigation.launch.py use_sim_time:=true set_initial_pose:=true
```

Click **Nav2 Goal** in RViz2 and pick a spot.

## Make your own world

`squarobot_gazebo/scripts/generate_worlds.py` creates each world **and** its matching map from one list of walls. Add your layout there and run it.
