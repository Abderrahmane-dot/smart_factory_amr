import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource

def generate_launch_description():
    pkg_dir = get_package_share_directory('smart_factory_amr')
    tb3_nav_dir = get_package_share_directory('turtlebot3_navigation2')
    nav2_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(tb3_nav_dir, 'launch', 'navigation2.launch.py')
        ),
        launch_arguments={
            'use_sim_time': 'True',
            'map': os.path.join(pkg_dir, 'maps', 'factory_map.yaml'),
            'params_file': os.path.join(pkg_dir, 'config', 'fast_burger.yaml'),
        }.items(),
    )
    return LaunchDescription([nav2_launch])
