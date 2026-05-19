from launch import LaunchDescription
from launch.actions import ExecuteProcess, TimerAction
from launch_ros.actions import Node


def generate_launch_description():

    # 1️⃣ delivery_control_node
    delivery_control = Node(
        package='rtreebot',
        executable='delivery_ctrl_basic',
        name='delivery_ctrl_basic',
        output='screen'
    )

    # 2️⃣ delivery_bridge_node
    delivery_bridge = Node(
        package='rtreebot',
        executable='delivery_bridge_basic',
        name='delivery_bridge_basic',
        output='log'
    )

    return LaunchDescription([
        delivery_bridge,
        
        TimerAction(
            period=1.0,
            actions=[delivery_control]
        ),
    ])

