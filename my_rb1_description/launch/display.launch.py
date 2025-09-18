import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.substitutions import Command
from launch_ros.actions import Node, SetParameter

def generate_launch_description():

    # Nombre del paquete y directorio
    package_description = "my_rb1_description"
    package_directory = get_package_share_directory(package_description)

    # Cargar URDF (si fuera xacro, funciona igual)
    urdf_file = "my_rb1_robot.urdf"
    robot_desc_path = os.path.join(package_directory, "urdf", urdf_file)

    with open(robot_desc_path, "r") as infp:
        robot_desc_content = infp.read()

    # Nodo: robot_state_publisher
    robot_state_publisher_node = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        name="robot_state_publisher",
        output="screen",
        emulate_tty=True,
        parameters=[{
            "use_sim_time": True,
            "robot_description": robot_desc_content
        }]
    )

    from launch.actions import TimerAction

    joint_state_publisher_gui_node = TimerAction(
        period=1.0,  # espera 1 segundo
        actions=[Node(
            package="joint_state_publisher_gui",
            executable="joint_state_publisher_gui",
            name="joint_state_publisher_gui"
        )]
    )

    # Nodo: rviz2
    rviz_node = Node(
        package="rviz2",
        executable="rviz2",
        name="rviz2",
        output="screen"
    )

    # Retornar descripción del Launch
    return LaunchDescription([
        SetParameter(name="use_sim_time", value=True),
        robot_state_publisher_node,
        joint_state_publisher_gui_node,
        rviz_node
    ])
