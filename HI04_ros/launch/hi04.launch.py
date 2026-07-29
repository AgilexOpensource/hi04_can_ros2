from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    port_name = LaunchConfiguration("port_name")
    can_interface = LaunchConfiguration("can_interface")
    node_id = LaunchConfiguration("node_id")
    node_name = LaunchConfiguration("node_name")
    frame_id = LaunchConfiguration("frame_id")
    quaternion_order = LaunchConfiguration("quaternion_order")
    normalize_quaternion = LaunchConfiguration("normalize_quaternion")
    publish_imu = LaunchConfiguration("publish_imu")
    publish_tf = LaunchConfiguration("publish_tf")
    tf_parent_frame = LaunchConfiguration("tf_parent_frame")

    declared_args = [
        DeclareLaunchArgument("port_name", default_value="can0"),
        DeclareLaunchArgument("can_interface", default_value="socketcan"),
        DeclareLaunchArgument("node_id", default_value="8"),
        DeclareLaunchArgument("node_name", default_value="hi04_node"),
        DeclareLaunchArgument("frame_id", default_value="hi04_link"),
        DeclareLaunchArgument("quaternion_order", default_value="wxyz"),
        DeclareLaunchArgument("normalize_quaternion", default_value="true"),
        DeclareLaunchArgument("publish_imu", default_value="true"),
        DeclareLaunchArgument("publish_tf", default_value="false"),
        DeclareLaunchArgument("tf_parent_frame", default_value="world"),
    ]

    hi04_node = Node(
        package="hi04_ros",
        executable="hi04_node",
        name=node_name,
        output="screen",
        parameters=[
            {
                "port_name": port_name,
                "can_interface": can_interface,
                "node_id": node_id,
                "frame_id": frame_id,
                "quaternion_order": quaternion_order,
                "normalize_quaternion": normalize_quaternion,
                "publish_imu": publish_imu,
                "publish_tf": publish_tf,
                "tf_parent_frame": tf_parent_frame,
            }
        ],
    )

    return LaunchDescription(declared_args + [hi04_node])
