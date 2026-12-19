# Contributing to Squarobot

Thanks for helping out. Squarobot is used by students and colleges, so small, clear changes are the most useful kind.

## Good first contributions

- Fix a step in the README that didn't work for you
- Add a new example to `squarobot_examples` (keep it under ~100 lines and explain what it teaches)
- Add a Gazebo world, with its matching map, through `squarobot_gazebo/scripts/generate_worlds.py`
- Tune a Nav2 or SLAM parameter and say what improved

## How to send a change

1. Fork the repo and branch off the ROS 2 branch you're working on (`humble`, `jazzy` or `gesture`). Don't target `main`, it's only the landing page.
2. Build and test before you push:
   ```bash
   colcon build --symlink-install
   colcon test && colcon test-result --verbose
   ```
3. Open a pull request against the same branch. Say what you changed, why, and how you tested it (simulation, real robot or both).

## Style

- Python follows the ROS 2 style (`ament_flake8`, `ament_pep257`). The tests check it.
- Launch files take `use_sim_time` so the same file works in simulation and on the robot.
- New files start with the Apache-2.0 header used in the rest of the repo.

## Firmware and motor driver

The ESP32 firmware and the `squarobot_hardware` driver are not in this repository. If you think there's a bug in them, open an issue with the steps to reproduce it or email team@robotry.in.

## Questions

Open a [discussion or issue](https://github.com/robotry-ai/Squarobot/issues), or email team@robotry.in.
