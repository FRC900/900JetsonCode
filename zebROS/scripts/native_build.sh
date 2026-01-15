#!/bin/bash

{
  cd ~/900JetsonCode/zebROS/src &&
  colcon build --symlink-install &&
  source ./install/setup.bash
} || {
  echo "Failed to build! Have you sourced ROS by running rosstd/rosjet?"
}