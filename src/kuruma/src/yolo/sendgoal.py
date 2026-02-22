#!/home/mowen/miniconda3/envs/majiaqi/bin/python3

# -*- coding: UTF-8 -*-

from move_base_msgs.msg import MoveBaseAction, MoveBaseGoal
import rospy
import actionlib
from sensor_msgs.msg import Image
import numpy as np
import cv2
import os
from CaseSoldier import predict
import faulthandler
from io import BytesIO
from PIL import Image as PILImage
import math
import threading

faulthandler.enable()

# 初始化 global 变量
test_path = "/home/mowen/1majiaqi_dir/src/send_yolo_pkg/src/result"
model_path = "/home/mowen/1majiaqi_dir/src/send_yolo_pkg/src/yolo/yolov5/runs/train/soldier/weights/best.pt"
image_path = "/home/mowen/1majiaqi_dir/src/send_yolo_pkg/src/result/temp_image.jpg"
yaml_path = "/home/mowen/1majiaqi_dir/src/send_yolo_pkg/src/yolo/data.yaml"

def ros_to_pil(msg):
    """将ROS图像消息转换为PIL图像"""
    try:
        # 获取图像数据并解码为PIL图像
        img_data = np.frombuffer(msg.data, dtype=np.uint8).reshape(msg.height, msg.width, -1)
        pil_image = PILImage.fromarray(img_data, 'RGB')
        return pil_image
    except Exception as e:
        rospy.logerr(f"Error converting ROS Image to PIL: {e}")
        return None

def get_latest_image():
    try:
        # 获取最新的图像消息
        latest_image = rospy.wait_for_message('/usb_cam/image_raw', Image, timeout=5.0)
        rospy.loginfo("Image received")
        # 将ROS图像消息转换为OpenCV图像
        pil_image = ros_to_pil(latest_image)
        if pil_image is not None:
            return cv2.cvtColor(np.array(pil_image), cv2.COLOR_RGB2BGR)
        else:
            return None
    except (rospy.ROSException) as e:
        rospy.logerr("Error getting image: {0}".format(e))
        return None

def process_image():
    latest_image = get_latest_image()
    if latest_image is not None:
        try:
            # 保存图像到临时文件
            temp_image_path = "/home/mowen/1majiaqi_dir/src/send_yolo_pkg/src/result/temp_image.jpg"
            cv2.imwrite(temp_image_path, latest_image)
            
            # 打印日志以确认图像保存成功
            rospy.loginfo(f"Image saved to {temp_image_path}")
            
            # 进行预测
            predict("temp_image.jpg")
            
            rospy.loginfo("Prediction completed ")
        except Exception as e:
            rospy.logerr("Error in process_image: {0}".format(e))
    else:
        rospy.logwarn("No image to process")

def process_image_threaded():
    """在子线程中处理图像"""
    rospy.loginfo("Starting image processing thread")
    thread = threading.Thread(target=process_image)
    thread.start()

# def euler_to_quaternion(roll, pitch, yaw):
#     """将欧拉角转换为四元数"""
#     qx = math.sin(roll / 2) * math.cos(pitch / 2) * math.cos(yaw / 2) - math.cos(roll / 2) * math.sin(pitch / 2) * math.sin(yaw / 2)
#     qy = math.cos(roll / 2) * math.sin(pitch / 2) * math.cos(yaw / 2) + math.sin(roll / 2) * math.cos(pitch / 2) * math.sin(yaw / 2)
#     qz = math.cos(roll / 2) * math.cos(pitch / 2) * math.sin(yaw / 2) - math.sin(roll / 2) * math.sin(pitch / 2) * math.cos(yaw / 2)
#     qw = math.cos(roll / 2) * math.cos(pitch / 2) * math.cos(yaw / 2) + math.sin(roll / 2) * math.sin(pitch / 2) * math.sin(yaw / 2)
#     return [qx, qy, qz, qw]

def create_goal(x, y,z,w):
    goal = MoveBaseGoal()
    goal.target_pose.pose.position.x = x
    goal.target_pose.pose.position.y = y
    goal.target_pose.pose.position.z = 0.0

    # 计算四元数
    # quaternion = euler_to_quaternion(0.0, 0.0, angle)
    goal.target_pose.pose.orientation.x = 0
    goal.target_pose.pose.orientation.y = 0
    goal.target_pose.pose.orientation.z = z
    goal.target_pose.pose.orientation.w = w

    return goal

def send_goals_python(goals):
    client = actionlib.SimpleActionClient('move_base', MoveBaseAction)
    client.wait_for_server()

    goal_number = len(goals)
    for i, goal in enumerate(goals):
        goal.target_pose.header.frame_id = "map"
        goal.target_pose.header.stamp = rospy.Time.now()
        client.send_goal(goal)
        str_log = "Send NO. {} Goal !!!".format(i+1)
        rospy.loginfo(str_log)

        wait = client.wait_for_result(rospy.Duration.from_sec(30.0))
        if not wait:
            str_log = "The NO. {} Goal Planning Failed for some reasons".format(i+1)
            rospy.loginfo(str_log)
        else:
            str_log = "The NO. {} Goal achieved success !!!".format(i+1)
            rospy.loginfo(str_log)
    
    return "Mission Finished."

if __name__ == '__main__':
    # 初始化ROS节点
    rospy.init_node('send_goals_python', anonymous=True)
    
    # 订阅图像话题
    # image_sub = rospy.Subscriber('/usb_cam/image_raw', Image)
    
    # 定义目标点
    goals = [
        # 越过第一个短黄线。
        create_goal(1.66676676273, 0.05,0.0, 1.0),  # 1
        # 避开黄线
        create_goal(2.1,0,0,1),                  # 2
        # 走到路尽头并且向左转。
        create_goal(3.1, 0.0,0,1),
        create_goal(3.12, 0.065,0.707,0.707),         # 3
        # 直走然后再左转。面向后
        create_goal(3.03899, 0.67084,1,0),                # 4
        # 转向。识别小人
        create_goal(2.24, 0.62, 0.707,0.707),       # 5
    ]
    # 发送目标点
    result = send_goals_python(goals)
    rospy.loginfo(result)
    
    # 在子线程中处理图像
    # process_image_threaded()
    
    goals = [
        #转向后
        create_goal(2.24, 0.62,1,0),              # 6       # 0.62---0.52
        create_goal(1.2, 0.62, 1,0),
        create_goal(1.2, 0.62, 0.707,0.707),      # 7
        # 转向
    ]
    result = send_goals_python(goals)
    rospy.loginfo(result)
    
    # 在子线程中处理图像
    # process_image_threaded()
    
    goals = [
        # 先朝向后
        create_goal(1.2, 0.62, 1,0),
        # 走到第二关开头并转向
        create_goal(0.2855, 0.62, 0.707,0.707),
        # 开始走了
        create_goal(0.2855, 1.23, 0.707,0.707),
        # 第二段行走，到达过弯起点
        create_goal(0.09518, 1.71, 0.40758758207,0.40758758207),
        # 开始过弯
        create_goal(1.0616,2.677, 0.707,0.707),
        # 先发一个点
        create_goal(1.1625,2.8795,0.3892,0.92115),
        # 到达弯的中间
        create_goal(1.7993,3.1828, 0,1),
        # 再发一个点
        create_goal(2.1722,2.8412,-0.5696,0.8219),
        # 还发
        create_goal(2.1722,2.8412,-0.5696,0.8219), 
        # mypose9.pose.position.x=3.07672
        # mypose9.pose.position.y=2.26885
        # mypose9.pose.orientation.z=0.707675
        # mypose9.pose.orientation.w=0.706538
        # 过弯终点
        create_goal(2.3088,2.2654,0,1),

        # # 过弯终点
        # create_goal(2.25209879875, 2.72185373306, -0.709368598962,0.704837705296),
        # # 转向
        # create_goal(2.35, 2.0, 0,1),
        # 直行起点
        create_goal(2.94814, 2.45767, 0.707,0.707),
        # 直行终点
        create_goal(3.1, 4.38, 1,0),
        # 第3次识别兵人
        create_goal(2.2, 4.38, 1,0),
        create_goal(2.2, 4.38, -0.707,0.707),
        # 转向
    ]
    
    result = send_goals_python(goals)
    rospy.loginfo(result)
    
    # 在子线程中处理图像
    # process_image_threaded()
    
    goals = [
        create_goal(2.2, 4.28, 1,0),
        # 第四次识别兵人
        create_goal(1.2, 4.28, 1,0),
        create_goal(1.2, 4.28, -0.707,0.707),
        create_goal(1.2, 4.28, 1,0),
        # 转向
    ]
    result = send_goals_python(goals)
    rospy.loginfo(result)
    
    # 在子线程中处理图像
    # process_image_threaded()
    
    goals = [
        create_goal(-0.14, 4.2, 1,0),
        create_goal(-0.14, 4.2, -0.707,0.707),
        # 避障
        create_goal(-4.5, 1.4, -0.707,0.707),
        # 终点
        create_goal(-4.77, -3.65, -0.707,0.707),
    ]
    result = send_goals_python(goals)
    rospy.loginfo(result)
    
    # 保持节点运行
    rospy.spin()
