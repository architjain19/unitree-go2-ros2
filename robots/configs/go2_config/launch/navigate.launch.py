# Copyright (c) 2021 Juan Miguel Jimeno
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http:#www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

# Autonomous navigation with Nav2 (map server, AMCL, planner, controller, behaviors).
# Requires a robot publishing /scan, e.g.:
#   ros2 launch go2_config gazebo.launch.py lidar:=laser world:=<.../indoor.world>
#   ros2 launch go2_config navigate.launch.py rviz:=true

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    this_package = FindPackageShare("go2_config")
    nav2_bringup = FindPackageShare("nav2_bringup")

    default_map_path = PathJoinSubstitution([this_package, "maps", "indoor.yaml"])
    default_params_file_path = PathJoinSubstitution(
        [this_package, "config", "autonomy", "navigation.yaml"]
    )
    nav2_launch_path = PathJoinSubstitution([nav2_bringup, "launch", "bringup_launch.py"])
    rviz_config_path = PathJoinSubstitution([nav2_bringup, "rviz", "nav2_default_view.rviz"])

    return LaunchDescription([
        DeclareLaunchArgument(
            name="map",
            default_value=default_map_path,
            description="Map yaml file (default: map of indoor.world)",
        ),
        DeclareLaunchArgument(
            name="params_file",
            default_value=default_params_file_path,
            description="Nav2 parameters file",
        ),
        DeclareLaunchArgument(
            name="use_sim_time",
            default_value="true",
            description="Use the simulation (Gazebo) clock. Set to false on the real robot",
        ),
        DeclareLaunchArgument(
            name="rviz",
            default_value="false",
            description="Run rviz",
        ),

        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(nav2_launch_path),
            launch_arguments={
                "map": LaunchConfiguration("map"),
                "params_file": LaunchConfiguration("params_file"),
                "use_sim_time": LaunchConfiguration("use_sim_time"),
                "autostart": "true",
            }.items(),
        ),

        Node(
            package="rviz2",
            executable="rviz2",
            name="rviz2",
            output="screen",
            arguments=["-d", rviz_config_path],
            condition=IfCondition(LaunchConfiguration("rviz")),
            parameters=[{"use_sim_time": LaunchConfiguration("use_sim_time")}],
        ),
    ])
