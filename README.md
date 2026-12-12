# Smart Factory Autonomous Mobile Robot (AMR) — ROS 2 Jazzy

End-to-end autonomous intralogistics simulation built with **ROS 2 Jazzy**, **Gazebo Sim**, **SLAM**, and **Nav2**. A differential-drive TurtleBot3 Burger navigates a multi-zone smart factory floor, executes a 6-station production logistics cycle, and performs real-time dynamic obstacle avoidance.

## Key Features
- **Custom 3D Factory Environment (`worlds/factory.world`):** Multi-room industrial layout featuring 6 color-coded operational zones (Raw Material Storage, Assembly Line, Quality Control, Packaging, Shipping/Drop-Off, and Charging Dock), static machinery, racks, and pallet obstacles.
- **2D Occupancy Grid Mapping (`maps/`):** Generated via LiDAR SLAM and tuned for accurate wall and obstacle inflation.
- **AMCL Localization & Nav2 Tuning (`config/fast_burger.yaml`):** Custom odometry noise models (`alpha1`–`alpha5`), DWB local trajectory critic parameters, and costmap inflation radii tuned for stable real-time simulation performance.
- **Autonomous 6-Station Mission (`smart_factory_amr/factory_mission.py`):** Python state-machine mission controller using `nav2_simple_commander` (`BasicNavigator`) with transit waypoints, costmap clearing, and automated retry recovery.
- **Dynamic Obstacle Avoidance:** Real-time LiDAR detection and global/local path replanning around newly spawned obstacles.

## Package Structure
```text
smart_factory_amr/
├── config/
│   └── fast_burger.yaml          # Tuned Nav2, AMCL, DWB & costmap parameters
├── launch/
│   ├── factory_sim.launch.py     # Launches Gazebo Sim with the custom factory world
│   └── factory_nav.launch.py     # Launches Nav2 stack, map server, AMCL & RViz2
├── maps/
│   ├── factory_map.pgm           # 2D occupancy grid map
│   └── factory_map.yaml          # Map metadata & resolution
├── smart_factory_amr/
│   └── factory_mission.py        # Autonomous 6-station logistics mission node
├── worlds/
│   └── factory.world             # Custom Gazebo SDF factory environment
├── package.xml
├── setup.cfg
└── setup.py
```

## Installation & Build
Prerequisites: **Ubuntu 24.04**, **ROS 2 Jazzy**, **Gazebo Sim**, `turtlebot3_gazebo`, `turtlebot3_navigation2`, and `nav2_simple_commander`.

```bash
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws/src
git clone https://github.com/Abderrahmane-dot/smart_factory_amr.git
cd ~/ros2_ws
colcon build --symlink-install
source install/setup.bash
```

## Running the Simulation
Open three terminals and run each component in order:

1. **Launch Gazebo Factory Simulation:**
   ```bash
   ros2 launch smart_factory_amr factory_sim.launch.py
   ```
2. **Launch Nav2 Navigation & RViz2:**
   ```bash
   ros2 launch smart_factory_amr factory_nav.launch.py
   ```
3. **Start the 6-Station Autonomous Mission:**
   ```bash
   ros2 run smart_factory_amr factory_mission
   ```

## Mission Workflow
1. **Raw Material Storage (Yellow)** — Load raw components
2. **Assembly Line (Orange)** — Deliver parts to assembly
3. **Quality Control (Purple)** — Automated inspection stop
4. **Packaging Zone (Cyan)** — Unload goods for packaging
5. **Shipping / Drop-Off (Blue)** — Final pallet drop-off
6. **Charging Dock (Green)** — Return to base and recharge
   ## Simulation Demo

### Autonomous 6-Station Logistics Navigation (RViz2 & Gazebo)
<img width="1278" height="745" alt="Autonomous 6-Station Logistics Navigation" src="https://github.com/user-attachments/assets/7155a3de-56ed-4002-af03-804fd0ba3cec" />

### Real-Time Dynamic Obstacle Avoidance
<img width="1275" height="744" alt="Real-Time Dynamic Obstacle Avoidance" src="https://github.com/user-attachments/assets/273437a0-93e3-46f6-b2bd-e00cd2c81185" />
