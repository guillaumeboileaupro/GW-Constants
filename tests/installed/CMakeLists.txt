cmake_minimum_required(VERSION 3.20)
project(gw_constants_installed_test LANGUAGES CXX)

find_package(gw_constants 0.1.0 EXACT CONFIG REQUIRED)
add_executable(installed_parity ../parity.cpp)
target_compile_features(installed_parity PRIVATE cxx_std_20)
target_link_libraries(installed_parity PRIVATE gw::gw_constants)

enable_testing()
add_test(NAME installed_parity COMMAND installed_parity)
