import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import Command, LaunchConfiguration
from launch_ros.actions import Node

def generate_launch_description():

    res_pkg_share = get_package_share_directory('abb_irb120_description')
    default_model_path = os.path.join(res_pkg_share, 'urdf', 'irb120.urdf.xacro')
    
    bringup_arg = DeclareLaunchArgument(
        name='bringup', 
        default_value='false',
        description='Run robot in simulation (false) or real hardware (true)'
    )

    robot_description_config = Command(['xacro ', LaunchConfiguration('model'), ' bringup:=', LaunchConfiguration('bringup')])
    
    params = {'robot_description': robot_description_config}

    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[params]
    )

    joint_state_publisher_gui_node = Node(
        package='joint_state_publisher_gui',
        executable='joint_state_publisher_gui',
        name='joint_state_publisher_gui'
    )

    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='screen',
    )

    return LaunchDescription([
        bringup_arg,
        DeclareLaunchArgument(name='model', default_value=default_model_path, description='Absolute path to robot urdf file'),
        robot_state_publisher_node,
        joint_state_publisher_gui_node,
        rviz_node
    ])