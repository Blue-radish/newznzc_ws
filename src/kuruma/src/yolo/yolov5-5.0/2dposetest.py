#!/usr/bin/env python
#coding:utf-8
import rospy
from geometry_msgs.msg import PoseWithCovarianceStamped
from std_msgs.msg import Header
import math
import time


def pose_pub(x_pos,y_pos,z_ori,w_ori):

    initial_pose_pub = rospy.Publisher('initialpose', PoseWithCovarianceStamped, queue_size=1)

    pose_msg=PoseWithCovarianceStamped()
    pose_msg.header.frame_id = "map"
    pose_msg.pose.pose.position.x = x_pos
    pose_msg.pose.pose.position.y = y_pos
    pose_msg.pose.covariance[0] = 0.25
    pose_msg.pose.covariance[6 * 1 + 1] = 0.25
    pose_msg.pose.covariance[6 * 5 + 5] = 0.06853891945200942
    pose_msg.pose.pose.orientation.z = z_ori
    pose_msg.pose.pose.orientation.w = w_ori

    initial_pose_pub.publish(pose_msg)

if __name__ == '__main__':
    #初始化节点
    rospy.init_node("initialpose_node")
    x_pos = 0.600830376148
    y_pos = 1.53548240662
    z_ori = 0.710345442368
    w_ori = 0.703853218012
    rate = rospy.Rate(10) # 10hz  
    while not rospy.is_shutdown():
        pose_pub(x_pos,y_pos,z_ori,w_ori)
        rate.sleep()
