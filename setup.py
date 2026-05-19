from setuptools import find_packages, setup

package_name = 'mediapipe_hand_tracker'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='rtree',
    maintainer_email='rtree@todo.todo',
    description='Mediapipe Hands tracker',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'hand_tracker_node= mediapipe_hand_tracker.hand_tracker_node:main',
        ],
    },
)
