#include "ros/ros.h"
#include "std_msgs/String.h"
#include <geometry_msgs/PoseWithCovarianceStamped.h>
#include <iostream>
#include <geometry_msgs/PoseStamped.h>
 
ros::Publisher initialpose_pub,goal_pub;
geometry_msgs::PoseWithCovarianceStamped initialpose_tmp;//设置为全局变量，可以一直被发布出来
geometry_msgs::PoseStamped goal_tmp;
 
void initialpose_handler(const geometry_msgs::PoseWithCovarianceStamped::ConstPtr& msg)
{
  double x=msg->pose.pose.position.x;
  double y=msg->pose.pose.position.y;
  std::cout<<"起点坐标：("<<x<<", "<<y<<")"<<std::endl;
  initialpose_tmp=*msg;
  // initialpose_tmp.header=msg->header;
  // initialpose_tmp.header=msg->header; 
  initialpose_pub.publish(initialpose_tmp);
}
 
void goal_handler(const geometry_msgs::PoseStamped::ConstPtr& msg)
{
  double x=msg->pose.position.x;
  double y=msg->pose.position.y;
  std::cout<<"终点坐标：("<<x<<", "<<y<<")"<<std::endl;
  goal_tmp=*msg;
  goal_pub.publish(*msg);
}
 
int main(int argc, char **argv)
{
  ros::init(argc, argv, "reveive_rviz");
  ros::NodeHandle nh;
 
  ros::Subscriber sub = nh.subscribe("/initialpose", 1, initialpose_handler);//1000改为1
  ros::Subscriber sub1 = nh.subscribe("/move_base_simple/goal", 1, goal_handler);//1000改为1
  initialpose_pub = nh.advertise<geometry_msgs::PoseWithCovarianceStamped>("initialpose_my", 1);
  goal_pub = nh.advertise<geometry_msgs::PoseStamped>("goal_my", 1);
 
  while(ros::ok())
  {
    ros::spinOnce();
  }
 
  return 0;
}