cmake_minimum_required(VERSION 3.16)
project(five_bars_control)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# Dépendances
find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(std_msgs REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(five_bars_kinematics REQUIRED)
find_package(generate_parameter_library REQUIRED)

# Code des paramètres, généré à partir du fichier YAML
generate_parameter_library(five_bars_control_parameters
  src/five_bars_control_parameters.yaml)

# Nœud de contrôle
add_executable(five_bars_control_node src/five_bars_control_node.cpp)
target_compile_features(five_bars_control_node PUBLIC cxx_std_17)
target_link_libraries(five_bars_control_node
  rclcpp::rclcpp
  ${std_msgs_TARGETS}
  ${geometry_msgs_TARGETS}
  five_bars_kinematics::five_bars_kinematics
  five_bars_control_parameters)

# Installation
install(TARGETS five_bars_control_node DESTINATION lib/${PROJECT_NAME})
install(DIRECTORY launch DESTINATION share/${PROJECT_NAME})

# Tests du nœud
if(BUILD_TESTING)
  find_package(ament_cmake_pytest REQUIRED)
  ament_add_pytest_test(test_control_node test/test_control_node.py
    TIMEOUT 60
    ENV FIVE_BARS_CONTROL_NODE=$<TARGET_FILE:five_bars_control_node>)
endif()

ament_package()
