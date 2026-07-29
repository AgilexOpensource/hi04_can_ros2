# hi04_ros

`hi04_ros` reads HI04 CANopen TPDO frames through SocketCAN and publishes decoded ROS2 topics.

The package directory is `HI04_ros/`, while the ROS package name is lowercase `hi04_ros` to satisfy ROS package naming rules.

## Topics

All topics are private to the node by default. With the default node name `hi04_node`, they appear under `/hi04_node/...`.

- `~/acceleration_mg` (`geometry_msgs/Vector3Stamped`): TPDO1 raw acceleration in mG.
- `~/angular_velocity_dps` (`geometry_msgs/Vector3Stamped`): TPDO2 angular velocity in deg/s.
- `~/euler_deg` (`geometry_msgs/Vector3Stamped`): TPDO3 roll, pitch, yaw in degrees.
- `~/quaternion` (`geometry_msgs/QuaternionStamped`): TPDO4 quaternion as ROS x, y, z, w.
- `~/pressure` (`sensor_msgs/FluidPressure`): TPDO6 pressure in Pa.
- `~/inclinometer_deg` (`geometry_msgs/Vector3Stamped`): TPDO7 X/Y inclinometer angle in degrees.
- `~/imu` (`sensor_msgs/Imu`): composed acceleration in m/s^2, angular velocity in rad/s, and quaternion orientation.

## Run

Bring up the CAN interface first:

```bash
sudo ip link set can0 up type can bitrate 500000
```

Build and source the workspace, then run:

```bash
ros2 launch hi04_ros hi04.launch.py port_name:=can0 node_id:=8
```

If the device sends quaternion fields in a different order, set `quaternion_order`. The default is `wxyz`.

```bash
ros2 launch hi04_ros hi04.launch.py quaternion_order:=xyzw
```

## Parameters

The node prints all parameter values when it starts.

- `port_name` (default: empty when running the node, `can0` in the launch file): CAN channel. When set, it takes precedence over `channel`.
- `channel` (default: `can0`): fallback CAN channel.
- `can_interface` (default: `socketcan`): `python-can` interface.
- `node_id` (default: `8`): CANopen node ID in the range 1 through 127.
- `frame_id` (default: `hi04_link`): message frame and TF child frame.
- `quaternion_order` (default: `wxyz`): component order received in TPDO4.
- `normalize_quaternion` (default: `true`): normalize quaternion output.
- `publish_imu` (default: `true`): publish the composed IMU topic.
- `publish_tf` (default: `false`): publish the sensor orientation to TF.
- `tf_parent_frame` (default: `world`): TF parent and RViz fixed frame.

## TF and RViz

Enable TF publishing with:

```bash
ros2 launch hi04_ros hi04.launch.py publish_tf:=true tf_parent_frame:=world
```

Set RViz **Fixed Frame** to `world`, then add the **TF** display. The transform is
published from `tf_parent_frame` to `frame_id` with zero translation and the
orientation received from TPDO4.
