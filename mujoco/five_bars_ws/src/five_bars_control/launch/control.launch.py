from pathlib import Path

import yaml
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    share = Path(get_package_share_directory("five_bars_description"))
    config = yaml.safe_load((share / "config" / "geometry.yaml").read_text(encoding="utf-8"))
    return LaunchDescription([
        Node(
            package="five_bars_control",
            executable="five_bars_control_node",
            output="screen",
            parameters=[{"geometry": config["geometry"], "limits": config["limits"]}],
        ),
    ])
