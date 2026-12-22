# Navigation

Nav2 plans a path on your map and drives the robot there, avoiding obstacles on the way.

<video autoplay muted loop playsinline preload="metadata" poster="../media/squarobot_nav_poster.jpg"><source src="../media/squarobot_nav.mp4" type="video/mp4"></video>

## 1. Start the robot

On the robot:

```bash
ros2 launch squarobot_bringup robot.launch.py
```

## 2. Start navigation with your map

On your laptop (stop SLAM first if it's running):

```bash
ros2 launch squarobot_navigation navigation.launch.py map:=$HOME/maps/my_room.yaml
```

## 3. Tell the robot where it is

In RViz2, click **2D Pose Estimate**, then click and drag on the map where the robot really is, pointing the way it faces.

## 4. Send a goal

Click **Nav2 Goal** and pick a spot on the map. Squarobot plans a path and drives there.

## Options

| Option | What it does |
|---|---|
| `map:=…` | The map to navigate on |
| `slam:=True` | Map and navigate at the same time, no saved map needed |
| `use_sim_time:=true` | For simulation |
| `set_initial_pose:=true` | Simulation only: sets the start pose for you |

## Send goals from Python

Drive to one place on the map, with x and y in metres:

```bash
ros2 run squarobot_examples go_to_goal --ros-args -p x:=1.0 -p y:=0.0
```

The `patrol` example visits a list of places instead. Both use the Nav2 Python API. See [Examples](examples.md).
