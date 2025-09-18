import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import Command, LaunchConfiguration
from launch_ros.actions import Node, SetParameter

def generate_launch_description():
    # Paquete de descripción del robot
    package_description = "my_rb1_description"
    package_directory = get_package_share_directory(package_description)

    # URDF del robot
    urdf_file = 'my_rb1_robot.urdf'
    robot_desc_path = os.path.join(package_directory, "urdf", urdf_file)
    print("URDF Loaded!")

    # Nodo: Robot State Publisher
    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher_node',
        output="screen",
        emulate_tty=True,
        parameters=[{
            'use_sim_time': True,
            'robot_description': Command(['xacro ', robot_desc_path])
        }]
    )

    # Argumentos para el spawn del robot
    declare_model_name = DeclareLaunchArgument(
        "model_name", 
        default_value="rb1_robot",
        description="Name of the robot model in Gazebo"
    )
    declare_spawn_x = DeclareLaunchArgument(
        "x", default_value="0.0",
        description="Spawn X coordinate"
    )
    declare_spawn_y = DeclareLaunchArgument(
        "y", default_value="0.0",
        description="Spawn Y coordinate"
    )
    declare_spawn_z = DeclareLaunchArgument(
        "z", default_value="0.15",
        description="Spawn Z coordinate (base_footprint height)"
    )

    # Nodo: Spawnear el robot en Gazebo
    gz_spawn_entity = Node(
        package="ros_gz_sim",
        executable="create",
        name="rb1_spawn",
        arguments=[
            "-name", LaunchConfiguration("model_name"),
            "-allow_renaming", "true",
            "-topic", "robot_description",
            "-x", LaunchConfiguration("x"),
            "-y", LaunchConfiguration("y"),
            "-z", LaunchConfiguration("z"),
        ],
        output="screen",
    )

    # Nodo: Parameter bridge para ROS 2 / Gazebo
    parameter_bridge_node = Node(
        package="ros_gz_bridge",
        executable="parameter_bridge",
        name="parameter_bridge",
        output="screen",
        arguments=[
            # Bidireccional: ROS ↔ Gazebo
            "/cmd_vel@geometry_msgs/msg/Twist@gz.msgs.Twist",

            # Unidireccional: Gazebo → ROS (sensores y odometría)
            "/odom@nav_msgs/msg/Odometry[gz.msgs.Odometry",
            "/scan@sensor_msgs/msg/LaserScan[gz.msgs.LaserScan",
            "/tf@tf2_msgs/msg/TFMessage[gz.msgs.Pose_V",
            "/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock",
        ],
    )

    # Retornar LaunchDescription
    return LaunchDescription([
        SetParameter(name="use_sim_time", value=True),
        robot_state_publisher_node,
        declare_model_name,
        declare_spawn_x,
        declare_spawn_y,
        declare_spawn_z,
        gz_spawn_entity,
        parameter_bridge_node,
    ])
