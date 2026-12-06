from glob import glob

from setuptools import find_packages, setup

package_name = 'squarobot_gesture'

setup(
    name=package_name,
    version='1.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml', 'requirements.txt']),
        ('share/' + package_name + '/launch', glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Robotry',
    maintainer_email='team@robotry.in',
    description='Drive Squarobot with hand gestures from a webcam.',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'gesture_teleop = squarobot_gesture.gesture_teleop:main',
        ],
    },
)
