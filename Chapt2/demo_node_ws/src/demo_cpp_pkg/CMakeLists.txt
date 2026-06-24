cmake_minimum_required(VERSION 3.8)
project(demo_cpp_pkg)



# find dependencies
find_package(ament_cmake REQUIRED)

find_package(rclcpp REQUIRED)
include_directories(include)

add_executable(cpp_node src/cpp_node.cpp)
ament_target_dependencies(cpp_node rclcpp)

add_executable(person_node src/person_node.cpp)
ament_target_dependencies(person_node rclcpp)

add_executable(learn_auto src/learn_auto.cpp)
ament_target_dependencies(learn_auto rclcpp)

add_executable(learn_shared_ptr src/learn_shared_ptr.cpp)
ament_target_dependencies(learn_shared_ptr rclcpp)

add_executable(learn_lambda src/learn_lambda.cpp)
ament_target_dependencies(learn_lambda rclcpp)

add_executable(learn_function src/learn_function.cpp)
ament_target_dependencies(learn_function rclcpp)

add_executable(learn_thread src/learn_thread.cpp)
ament_target_dependencies(learn_thread rclcpp)

install(TARGETS
cpp_node 
person_node 
learn_auto 
learn_shared_ptr 
learn_lambda 
learn_function 
learn_thread
DESTINATION lib/${PROJECT_NAME}
)
# uncomment the following section in order to fill in
# further dependencies manually.
# find_package(<dependency> REQUIRED)


ament_package()
