cmake_minimum_required(VERSION 3.5)
project(ros_nt_bridge)

find_package(ament_cmake REQUIRED)
find_package(ament_cmake_python REQUIRED)

ament_python_install_package(${PROJECT_NAME})

install(DIRECTORY
  launch/
  DESTINATION share/${PROJECT_NAME}/launch
)

install(DIRECTORY
  ros_nt_bridge/
  DESTINATION share/${PROJECT_NAME}
)

ament_package()
