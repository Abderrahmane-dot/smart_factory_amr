import math
import time
import rclpy
from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult

def create_pose(navigator: BasicNavigator, x: float, y: float, yaw: float) -> PoseStamped:
    pose = PoseStamped()
    pose.header.frame_id = 'map'
    pose.header.stamp = navigator.get_clock().now().to_msg()
    pose.pose.position.x = float(x)
    pose.pose.position.y = float(y)
    pose.pose.position.z = 0.0
    pose.pose.orientation.x = 0.0
    pose.pose.orientation.y = 0.0
    pose.pose.orientation.z = math.sin(yaw / 2.0)
    pose.pose.orientation.w = math.cos(yaw / 2.0)
    return pose

def go_to(navigator, x, y, yaw, log_progress=True):
    goal_pose = create_pose(navigator, x, y, yaw)
    navigator.goToPose(goal_pose)
    last_print = 0.0
    while not navigator.isTaskComplete():
        feedback = navigator.getFeedback()
        now = time.time()
        if log_progress and feedback and (now - last_print) > 2.5:
            print(f"   -> Distance remaining: {feedback.distance_remaining:.2f} m")
            last_print = now
    return navigator.getResult()

def execute_station(navigator, task_name, waypoints, goal, action_msg):
    print("==================================================")
    print(f"[TASK] Navigating to: {task_name}")
    for wx, wy, wyaw in waypoints:
        res = go_to(navigator, wx, wy, wyaw, log_progress=False)
        if res != TaskResult.SUCCEEDED:
            navigator.clearAllCostmaps()
            time.sleep(0.5)
            go_to(navigator, wx, wy, wyaw, log_progress=False)

    gx, gy, gyaw = goal
    for attempt in range(1, 3):
        if attempt > 1:
            print(f"[RETRY] Re-attempting {task_name}...")
            navigator.clearAllCostmaps()
            time.sleep(0.8)
        result = go_to(navigator, gx, gy, gyaw, log_progress=True)
        if result == TaskResult.SUCCEEDED:
            print(f"[OK] Arrived at {task_name}")
            print(f"[ACTION] {action_msg}\n")
            time.sleep(3.0)
            return True
    print(f"[ERROR] Failed to reach {task_name}!")
    return False

def main():
    rclpy.init()
    navigator = BasicNavigator()

    navigator.setInitialPose(create_pose(navigator, 0.0, 0.0, 0.0))
    print("\n[SYSTEM] Waiting for Nav2 & AMCL localization to activate...")
    navigator.waitUntilNav2Active()
    print("[SYSTEM] Nav2 Active! Starting Smart Factory Autonomous Mission.\n")

    mission = [
        ("1/6 - RAW MATERIAL STORAGE (Yellow)",  [(2.3, 2.2, 1.57), (2.3, 4.5, 1.57)], (1.0, 6.7, 1.57),  "Loading raw components (3s)..."),
        ("2/6 - ASSEMBLY LINE (Orange)",         [(2.3, 4.5, 0.0),  (6.0, 4.5, 1.57)], (6.0, 6.7, 1.57),  "Delivering parts to assembly (3s)..."),
        ("3/6 - QUALITY CONTROL (Purple)",       [(6.0, 4.5, 0.0),  (9.5, 4.6, 1.57)], (11.0, 6.7, -1.57),"Running QC inspection scan (3s)..."),
        ("4/6 - PACKAGING ZONE (Cyan)",          [(9.5, 4.6, -1.57),(8.0, 1.8, -1.57)], (6.2, 0.4, -1.57), "Unloading for packaging (3s)..."),
        ("5/6 - SHIPPING / DROP-OFF (Blue)",     [(8.5, 0.4, 0.0)],                    (11.5, 0.3, 0.0),  "Final drop-off at shipping dock (3s)..."),
        ("6/6 - CHARGING DOCK (Green)",          [(8.5, 0.4, 3.14), (4.5, 0.6, 3.14)], (0.0, 0.0, 0.0),   "Docked! Recharging battery.")
    ]

    completed = 0
    for name, wps, goal, msg in mission:
        if execute_station(navigator, name, wps, goal, msg):
            completed += 1
        else:
            break

    print("==================================================")
    if completed == len(mission):
        print("[SUCCESS] Full Smart Factory Production Cycle Complete (6/6)!")
    else:
        print(f"[INCOMPLETE] Stopped after {completed}/{len(mission)} stations.")
    rclpy.shutdown()

if __name__ == '__main__':
    main()
