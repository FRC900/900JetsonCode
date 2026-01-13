#!/usr/bin/env python3
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, ExecuteProcess
from launch.launch_description_sources import AnyLaunchDescriptionSource
from launch.substitutions import PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare

def generate_launch_description():
    nt_client = IncludeLaunchDescription(
        AnyLaunchDescriptionSource(
            PathJoinSubstitution([
                FindPackageShare('ros_networktables_bridge_host'),
                'launch',
                'nt_client.launch'
            ])
        ),
        launch_arguments={'nt_host': '172.25.160.1'}.items()
    )

    pinger = ExecuteProcess(
        cmd=['python3', PathJoinSubstitution([
            FindPackageShare('ros_nt_bridge'),
            'src',
            'pinger.py'
        ])],
        output='screen'
    )

    return LaunchDescription([nt_client, pinger])
