# 1. PC setup

Your laptop runs RViz2 and, while you're learning, SLAM and Nav2.

=== "Humble"

    You need **Ubuntu 22.04** with [ROS 2 Humble Desktop](https://docs.ros.org/en/humble/Installation/Ubuntu-Install-Debs.html).

    ```bash
    sudo apt update
    sudo apt install -y python3-colcon-common-extensions python3-rosdep python3-vcstool git

    mkdir -p ~/squarobot_ws/src && cd ~/squarobot_ws/src
    git clone -b humble https://github.com/robotry-ai/Squarobot.git squarobot

    cd ~/squarobot_ws
    sudo rosdep init 2>/dev/null; rosdep update
    rosdep install --from-paths src --ignore-src -y
    colcon build --symlink-install

    echo "source ~/squarobot_ws/install/setup.bash" >> ~/.bashrc
    source ~/.bashrc
    ```

=== "Jazzy"

    You need **Ubuntu 24.04** with [ROS 2 Jazzy Desktop](https://docs.ros.org/en/jazzy/Installation/Ubuntu-Install-Debs.html).

    ```bash
    sudo apt update
    sudo apt install -y python3-colcon-common-extensions python3-rosdep python3-vcstool git

    mkdir -p ~/squarobot_ws/src && cd ~/squarobot_ws/src
    git clone -b jazzy https://github.com/robotry-ai/Squarobot.git squarobot

    cd ~/squarobot_ws
    sudo rosdep init 2>/dev/null; rosdep update
    rosdep install --from-paths src --ignore-src -y
    colcon build --symlink-install

    echo "source ~/squarobot_ws/install/setup.bash" >> ~/.bashrc
    source ~/.bashrc
    ```

## Check it worked

```bash
ros2 launch squarobot_description display.launch.py
```

RViz2 should open with the robot model. Move the sliders in the small window to turn the wheels.

![Squarobot model and its frames in RViz2](../images/robot_model.jpg){ width="480" }

## Set the ROS domain

The robot and your laptop must use the same `ROS_DOMAIN_ID`. Add this to `~/.bashrc` on **both**:

```bash
export ROS_DOMAIN_ID=30   # any number from 0 to 101, the same on both machines
```
