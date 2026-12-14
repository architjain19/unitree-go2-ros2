# unitree go2 ros2 - champ config

> This package contains the configuration files for the Unitree Go2 robot configured with the CHAMP controller in ROS 2 (humble). It includes development of config package along with upgrade in robot description model for ROS 2 Humble distribution.

## Unitree Go2:
<div style="display: flex; gap: 50px;">
  <img src="https://oss-global-cdn.unitree.com/static/c487f93e06954100a44fac4442b94d94_288x238.png" width="250" />
  <img src=".docs/gazebo_launch.png" width="350" /> 
</div>

> Unitree Robotics is focusing on the R&D, production, and sales of consumer and industry-class high-performance general-purpose legged and humanoid robots, six-axis manipulators, and so on. We attaches great importance to independent research and development and technological innovation, fully self-researching key core robot components such as motors, reducers, controllers, LIDAR and high-performance perception and motion control algorithms, integrating the entire robotics industry chain.

## CHAMP Controller:
![champ](https://raw.githubusercontent.com/chvmp/champ/master/docs/images/robots.gif)

> CHAMP is an open source development framework for building new quadrupedal robots and developing new control algorithms. The control framework is based on [*"Hierarchical controller for highly dynamic locomotion utilizing pattern modulation and impedance control : implementation on the MIT Cheetah robot"*](https://dspace.mit.edu/handle/1721.1/85490).

## Resources:
- [go2 description (URDF model)](https://github.com/unitreerobotics/unitree_ros/tree/master/robots/go2_description) 
- [champ robot (configs)](https://github.com/chvmp/robots)
- [champ controller](https://github.com/chvmp/champ)

## Tested on:
- Ubuntu 22.04 (ROS2 Humble)

## Current state of package:

- &check; Configure go2 robot with champ config
- &check; Robots Configurations.
    - &check; Porting of robot description packages to ROS 2.
    - &check; Porting of robot URDF to ROS2 (add new ros2_control tag).
    - &check; Porting of robot configuration to ROS2.
    - &check; Porting of robot launch Files to ROS2.
- &check; Upgrade go2 description model for ros2 humble
- &check; Spawning go2 in gazebo environment.
- &check; Working rviz only demo.
- &check; Working Gazebo with teleoperated robot.
- &check; Adding IMU and 2D LiDAR.
- &check; Adding 3D LiDAR (Velodyne).
- &check; Working Gazebo demo with SLAM.
- &check; Working Gazebo demo with nav2 integration.

## 1. Installation

### 1.0 Install ROS-based dependencies:
```bash
sudo apt install ros-humble-gazebo-ros-pkgs
sudo apt install ros-humble-gazebo-ros2-control
sudo apt install ros-humble-xacro
sudo apt install ros-humble-robot-localization
sudo apt install ros-humble-ros2-controllers
sudo apt install ros-humble-ros2-control
sudo apt install ros-humble-velodyne
sudo apt install ros-humble-velodyne-gazebo-plugins
sudo apt install ros-humble-velodyne-description
sudo apt install ros-humble-teleop-twist-keyboard
```

Optional, for the SLAM / navigation launch files:
```bash
sudo apt install ros-humble-navigation2 ros-humble-nav2-bringup ros-humble-slam-toolbox
```

> `rosdep install` in the next step resolves the same packages from the `package.xml` files, so you can skip the list above if you use rosdep.

### 1.1 Clone and install all dependencies:
    
```bash
sudo apt install -y python3-rosdep
rosdep update

cd <your_ws>/src
git clone -b humble https://github.com/architjain19/unitree-go2-ros2.git
cd <your_ws>
rosdep install --from-paths src --ignore-src -r -y
```

### 1.2 Build your workspace:
```bash
cd <your_ws>
colcon build --symlink-install
. <your_ws>/install/setup.bash
```

> On machines with limited RAM (8 GB or less), limit build parallelism to avoid swapping:
> `MAKEFLAGS="-j2" colcon build --symlink-install --parallel-workers 2`
## 2. Quick Start

You don't need a physical robot to run the following demos. Make sure you have ros2_control, gazebo ros, controller manager packages installed in your ros2 setup.

### 2.1 Gazebo demo: Run the Gazebo environment
```bash
ros2 launch go2_config gazebo.launch.py
```
![Go2 Gazebo Launch](.docs/gazebo_launch.png)

### 2.2 Walking demo in RVIZ: Run the gazebo along with rviz
```bash
ros2 launch go2_config gazebo.launch.py rviz:=true
```
![Go2 Gazebo RViz Launch](.docs/gazebo_rviz_launch.png)

To spawn the robot in a different world, pass the **absolute** path of the world file (`default.world`, `outdoor.world` and `playground.world` ship with `go2_config`):
```bash
ros2 launch go2_config gazebo.launch.py world:=$(ros2 pkg prefix go2_config)/share/go2_config/worlds/outdoor.world
```
> Larger worlds such as `outdoor.world` can take a while to load the first time, as Gazebo downloads their models.

### 2.3 Run the teleop node (in a new terminal):

CHAMP teleop (recommended, smoother gait; supports keyboard and joystick):
```bash
ros2 launch champ_teleop teleop.launch.py
# joystick: ros2 launch champ_teleop teleop.launch.py use_joy:=true
```

Or the standard ROS 2 keyboard teleop:
```bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard
```
Both publish on `/cmd_vel`, which the CHAMP controller listens to.
https://github.com/user-attachments/assets/bcfeec70-12c5-49b8-b7a7-da4fa9b6dea5

### 2.4 Go2 Velodyne Config Gazebo demo: Run the Gazebo environment
```bash
ros2 launch go2_config gazebo_velodyne.launch.py 
```
![Go2 Velodyne Gazebo Launch](.docs/gazebo_velodyne_launch.png)

### 2.5 Go2 Velodyne Config Walking/PointCloud demo in RVIZ: Run the gazebo along with rviz
```bash
ros2 launch go2_config gazebo_velodyne.launch.py rviz:=true
```

> Note: in RViz, add a PointCloud2 display and set its topic to `/velodyne_points`.

![Go2 Velodyne Gazebo RViz Launch](.docs/gazebo_velodyne_rviz_launch.png)

### 2.6 Go2 2D LiDAR Config Gazebo demo: Run the Gazebo environment

The 2D LiDAR is modelled on a Hokuyo UST-10LX (270° field of view, 1081 samples, 0.06–10 m, 40 Hz) and publishes `/scan`. Select it with the `lidar` launch argument:

```bash
ros2 launch go2_config gazebo.launch.py lidar:=laser
```

To run Gazebo along with RViz:
```bash
ros2 launch go2_config gazebo.launch.py lidar:=laser rviz:=true
```

> `gazebo.launch.py lidar:=velodyne` mounts the Velodyne VLP-16 and is equivalent to `gazebo_velodyne.launch.py`.

### 2.7 Launch arguments

Both `gazebo.launch.py` and `gazebo_velodyne.launch.py` accept:

| Argument | Default | Description |
|---|---|---|
| `rviz` | `false` | Start RViz |
| `lidar` | `none` | LiDAR to mount: `none`, `laser` (2D, `/scan`) or `velodyne` (3D, `/velodyne_points`). `gazebo.launch.py` only |
| `gui` | `true` | Start the Gazebo client window. Set `gui:=false` (or `headless:=true`) to run the simulation without it, which saves a lot of CPU/GPU. |
| `world` | `go2_config/worlds/default.world` | Absolute path to a Gazebo world file. Also available: `indoor.world` (lightweight room for SLAM/navigation), `outdoor.world`, `playground.world` |
| `world_init_x`, `world_init_y`, `world_init_z`, `world_init_heading` | `0.0`, `0.0`, `0.275`, `0.0` | Spawn pose |
| `robot_name` | `go2` | Gazebo entity name |
| `use_sim_time` | `true` | Use the Gazebo clock |

### 2.8 Useful topics

| Topic | Description |
|---|---|
| `/cmd_vel` | Velocity command input to the CHAMP controller |
| `/joint_states` | Joint positions/velocities |
| `/imu/data` | IMU (100 Hz) |
| `/odom/ground_truth` | Ground-truth pose from Gazebo |
| `/velodyne_points` | 3D point cloud (Velodyne config) |
| `/scan` | 2D laser scan (`lidar:=laser`) |
| `/map` | Occupancy grid from SLAM |

### 2.9 Odometry

| Topic | Source | Description |
|---|---|---|
| `/odom/raw` | `champ_base` `state_estimation_node` | Leg odometry: body velocity from the motion of the feet in contact with the ground, integrated into a pose. Its heading drifts, so use it as a velocity source. |
| `/odom/local` | `robot_localization` EKF (`base_to_footprint_ekf`) | Height and roll/pitch of `base_link` above `base_footprint`, from the leg kinematics and IMU. |
| `/odom` | `robot_localization` EKF (`footprint_to_odom_ekf`) | Main odometry: fuses `/odom/raw` velocities with IMU yaw and yaw rate. Publishes the `odom → base_footprint` TF. Use this for navigation and SLAM. |
| `/odom/ground_truth` | Gazebo `p3d` plugin | Exact pose from the simulator, for evaluation only. |

With the default `odom_scaler`, `/odom` matches ground truth within about 3% when walking forward at 0.2–0.3 m/s, and within about 4% when walking sideways.

### 2.10 SLAM (2D mapping with slam_toolbox)

Mapping uses [slam_toolbox](https://github.com/SteveMacenski/slam_toolbox) in online async mode with the 2D LiDAR. Run each command in a new terminal:

```bash
# 1. Simulation with the 2D LiDAR in the indoor test world
ros2 launch go2_config gazebo.launch.py lidar:=laser rviz:=false \
    world:=$(ros2 pkg prefix go2_config)/share/go2_config/worlds/indoor.world

# 2. SLAM, with RViz showing the map
ros2 launch go2_config slam.launch.py rviz:=true

# 3. Drive the robot around
ros2 launch champ_teleop teleop.launch.py

# 4. Save the map
ros2 run nav2_map_server map_saver_cli -f ~/go2_map --ros-args -p save_map_timeout:=10.0
```

Notes:
- slam_toolbox adds a new scan to the map only after the robot has **moved about 0.5 m** (`minimum_travel_distance` in `config/autonomy/slam.yaml`). Turning in place does not add scans, so walk around to build the map.
- The SLAM parameters are in `robots/configs/go2_config/config/autonomy/slam.yaml`. `slam.launch.py` uses the simulation clock by default; pass `use_sim_time:=false` on a real robot.
- The `map → odom` transform is published by slam_toolbox; `odom → base_footprint` comes from the odometry EKF (see [Odometry](#29-odometry)).

### 2.11 Navigation (nav2)

Autonomous navigation uses [Nav2](https://docs.nav2.org/) with a saved map, AMCL localization and the Regulated Pure Pursuit controller (walk forward, turn in place). A map of `indoor.world` is included. Run each command in a new terminal:

```bash
# 1. Simulation with the 2D LiDAR in the indoor test world
ros2 launch go2_config gazebo.launch.py lidar:=laser rviz:=false \
    world:=$(ros2 pkg prefix go2_config)/share/go2_config/worlds/indoor.world

# 2. Nav2 with the indoor map, with RViz
ros2 launch go2_config navigate.launch.py rviz:=true
```

Then send goals with the **Nav2 Goal** button in RViz. AMCL starts at the spawn pose, so no initial pose is needed in the indoor world.

Notes:
- Use your own map with `map:=/path/to/map.yaml` (for example one saved in [SLAM](#210-slam-2d-mapping-with-slam_toolbox)). If the robot does not start at the map origin, set the initial pose with **2D Pose Estimate** in RViz.
- The Nav2 parameters are in `robots/configs/go2_config/config/autonomy/navigation.yaml`. Speed limits: 0.3 m/s forward, 0.5 rad/s turning. The footprint covers the body, head and rear knees.
- `navigate.launch.py` uses the simulation clock by default; pass `use_sim_time:=false` on a real robot.
- If Nav2 stops during startup (the log ends at `Configuring <server>` and no `Managed nodes are active` follows for the navigation servers), stop it and launch it again. On a busy CPU the default DDS middleware can drop a startup reply; starting Nav2 a few seconds after Gazebo makes this less likely.

## 3. Tuning gait parameters

The gait configuration for the Go2 is in [`robots/configs/go2_config/config/gait/gait.yaml`](robots/configs/go2_config/config/gait/gait.yaml).

![CHAMP Setup Assistant](https://raw.githubusercontent.com/chvmp/champ_setup_assistant/master/docs/images/gait_parameters.png)

- **Knee Orientation** `knee_orientation` - How the knees should be bent. You can configure the robot to follow the following orientation .>> .>< .<< .<> where dot is the front side of the robot.

- **Max Linear Velocity X** `max_linear_velocity_x` (meters/second) - Robot's maximum forward/reverse speed.

- **Max Linear Velocity Y** `max_linear_velocity_y` (meters/second) - Robot's maximum speed when moving sideways.

- **Max Angular Velocity Z** `max_angular_velocity_z` (radians/second)- Robot's maximum rotational speed.

- **Stance Duration** `stance_duration` (seconds)- How long should each leg spend on the ground while walking. You can set this to default(0.25) if you're not sure. The higher the stance duration the further the displacement is from the reference point.

- **Leg Swing Height** `swing_height` (meters)- Trajectory height during swing phase.

- **Leg Stance Height** `stance_depth` (meters)- Trajectory depth during stance phase.

- **Robot Walking Height** `nominal_height` (meters) - Distance from hip to the ground while walking. Take note that setting this parameter too high can get your robot unstable.

- **CoM X Translation** `com_x_translation` (meters) - You can use this parameter to move the reference point in the X axis. This is useful when you want to compensate for the weight if the center of mass is not in the middle of the robot (from front hip to rear hip). For instance, if you find that the robot is heavier at the back, you'll set a negative value to shift the reference point to the back.

- **Odometry Scaler** `odom_scaler` - You can use this parameter as a multiplier to the calculated velocities for dead reckoning. This can be useful to compensate odometry errors on open-loop systems. The Go2 default (`1.08`) was calibrated by comparing `/odom` with `/odom/ground_truth` in Gazebo. If you change the gait, the contact parameters or the joint controller gains, recalibrate it the same way.

## Troubleshooting

- **`ekf_node` dies with `libdiagnostic_updater.so: cannot open shared object file`**: your ROS packages are out of sync (a newer `robot_localization` with an older `diagnostic_updater`). Update them:
  ```bash
  sudo apt update && sudo apt upgrade
  ```
- **`gazebo_ros2_control: Parameter 'hold_joints' has already been declared`**: harmless. It is printed once per extra `ros2_control` block (one block per leg). The controllers still load and become active.
- **The robot is invisible in Gazebo when you use your own launch file**: the meshes use `package://` URIs, which Gazebo looks up in `GAZEBO_MODEL_PATH`. The `go2_config` launch files and `gazebo_ros`'s `gazebo.launch.py` set it for you. Otherwise, add the directory that contains the description package:
  ```bash
  export GAZEBO_MODEL_PATH=$(ros2 pkg prefix go2_description)/share:$GAZEBO_MODEL_PATH
  ```
- **The robot keeps walking after you stop sending commands**: the controller holds the last `/cmd_vel`. Send a zero twist, or use the stop key of your teleop node.
- **A world takes very long to load**: Gazebo downloads missing models on first use. Wait, or run `gazebo <world_file> --verbose` once to cache them.
- **Gazebo is slow or the robot is unstable on a low-end machine**: run with `gui:=false` and use RViz for visualization, or use `gazebo.launch.py` (no Velodyne). Close other heavy applications.
- **Check that the controllers are running**:
  ```bash
  ros2 control list_controllers
  # joint_states_controller        active
  # joint_group_effort_controller  active
  ```

Found a bug or have a question? Please open an [issue](https://github.com/architjain19/unitree-go2-ros2/issues).

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch from `humble` (`git checkout -b feat/amazing-feature`)
3. Commit your changes using [conventional commits](https://www.conventionalcommits.org) (`git commit -m 'feat: add some amazing feature'`)
4. Push to the branch (`git push origin feat/amazing-feature`)
5. Open a Pull Request against the `humble` branch

## Acknowledgements

This project builds upon and incorporates work from the following projects:

* [Unitree Robotics](https://github.com/unitreerobotics/unitree_ros) - For the Go2 robot description (URDF model).
* [CHAMP](https://github.com/chvmp/champ) - For the quadruped controller framework.
* [CHAMP Robots](https://github.com/chvmp/robots) - For robot configurations and setup examples.

We are grateful to the developers and contributors of these projects for their valuable work.
