# Gesture control

Drive Squarobot by showing your hand to a webcam. MediaPipe finds 21 points on your hand, the node counts raised fingers and publishes `/cmd_vel`.

Gesture control is on the [`gesture`](https://github.com/robotry-ai/Squarobot/tree/gesture) branch (ROS 2 Humble).

## Install

```bash
pip3 install --user -r ~/squarobot_ws/src/squarobot/squarobot_gesture/requirements.txt
```

## Run

=== "With simulation"

    ```bash
    ros2 launch squarobot_gesture gesture_sim.launch.py   # add slam:=true to map while you drive
    ```

=== "With the real robot"

    Start the robot, then on your laptop:

    ```bash
    ros2 run squarobot_gesture gesture_teleop
    ```

## Gestures

| Hand | Robot |
|---|---|
| Index finger up | Forward |
| Two fingers | Turn left |
| Three fingers | Turn right |
| Four fingers, thumb folded | Backward |
| Open hand, fist, or no hand | Stop |

A gesture must be held for 3 frames before the robot reacts, stopping is immediate, and the robot stops if your hand leaves the camera for more than half a second.
