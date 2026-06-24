cmake_minimum_required(VERSION 3.8)
project(demo_cpp_pkg)



# find dependencies
find_package(ament_cmake REQUIRED)

find_package(rclcpp REQUIRED)

add_executable(cpp_node src/cpp_node.cpp)

ament_target_dependencies(cpp_node rclcpp)

install(TARGETS
cpp_node
DESTINATION lib/${PROJECT_NAME}
)
# uncomment the following section in order to fill in
# further dependencies manually.
# find_package(<dependency> REQUIRED)


ament_package()
