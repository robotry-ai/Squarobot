from setuptools import find_packages, setup

package_name = 'squarobot_examples'

setup(
    name=package_name,
    version='1.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    extras_require={'test': ['pytest']},
    tests_require=['pytest'],
    zip_safe=True,
    maintainer='robotry',
    maintainer_email='team@robotry.in',
    description='Beginner-friendly Python examples for Squarobot.',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'drive_square = squarobot_examples.drive_square:main',
            'obstacle_avoidance = squarobot_examples.obstacle_avoidance:main',
            'go_to_goal = squarobot_examples.go_to_goal:main',
            'patrol = squarobot_examples.patrol:main',
        ],
    },
)
