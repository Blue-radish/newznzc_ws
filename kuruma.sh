#!/bin/bash

gnome-terminal -- bash -c "roscore" &&
sleep 3

gnome-terminal -- bash -c "rosrun car_bringup newt.py" &&
sleep 4

gnome-terminal -- bash -c "roslaunch nav_demo nav777.launch"
# gnome-terminal -- bash -c "roslaunch nav_demo nav777.launch" &&
# sleep 6

# gnome-terminal -- bash -c "rosrun kuruma point.py"