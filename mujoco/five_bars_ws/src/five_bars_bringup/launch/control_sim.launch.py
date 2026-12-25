"""Simulation MuJoCo + ros2_control + nœud de contrôle du système 5 barres.

    ros2 launch five_bars_bringup control_sim.launch.py [rviz:=true] [use_viewer:=false]
"""
from pathlib import Path

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource


def include_launch(package, filename):
    path = Path(get_package_share_directory(package)) / "launch" / filename
    return IncludeLaunchDescription(PythonLaunchDescriptionSource(str(path)))


def generate_launch_description():
    return LaunchDescription([
        include_launch("five_bars_bringup", "ros2_control_sim.launch.py"),
        include_launch("five_bars_control", "control.launch.py"),
    ])
