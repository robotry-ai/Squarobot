# FAQ

??? question "Do I need to know ROS 2 already?"
    No. Start with the free [Robot Playground](https://robotry.in/playground/mobile/) and the [50 Days of Robotics](https://robotry.in/course/robotics-and-ros2-easy-guide-free/) course, then follow this manual from the Quick Start.

??? question "Which ROS 2 versions are supported?"
    Humble on Ubuntu 22.04 and Jazzy on Ubuntu 24.04, each on its own branch.

??? question "Is Squarobot open source?"
    The ROS 2 packages are open source under Apache-2.0. The microcontroller firmware and base driver ship pre-installed and aren't published, but their interface is fully documented in the [hardware interface](hardware-interface.md).

??? question "Can I run SLAM and Nav2 on the robot itself?"
    Yes. They run on the Raspberry Pi 5 too. While learning, running them on your laptop makes it easier to watch and change things.

??? question "Can I add my own sensors?"
    Yes. A camera or IMU becomes another ROS 2 node and topic on the Raspberry Pi.

??? question "Where can I buy a Squarobot?"
    On [robotry.in/squarobot](https://robotry.in/squarobot/). For bulk orders for a lab or a workshop, email [team@robotry.in](mailto:team@robotry.in).
