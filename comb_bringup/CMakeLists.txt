cmake_minimum_required(VERSION 3.8)
project(comb_bringup)

find_package(ament_cmake REQUIRED)
install(DIRECTORY config launch legacy_host media udev DESTINATION share/${PROJECT_NAME})
install(FILES LICENSE.bringup DESTINATION share/${PROJECT_NAME})
if(BUILD_TESTING)
  find_package(ament_cmake_pytest REQUIRED)
  ament_add_pytest_test(installed_description test/test_description.py)
endif()

ament_package()
