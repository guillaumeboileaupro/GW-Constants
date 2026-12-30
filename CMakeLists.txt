cmake_minimum_required(VERSION 3.20)
project(gw_constants VERSION 0.1.0 LANGUAGES CXX)
add_library(gw_constants INTERFACE)
target_include_directories(gw_constants INTERFACE "$<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>" "$<INSTALL_INTERFACE:include>")
target_compile_features(gw_constants INTERFACE cxx_std_17)
install(TARGETS gw_constants EXPORT gwConstantsTargets)
install(DIRECTORY include/ DESTINATION include)

include(CMakePackageConfigHelpers)
set(gw_constants_cmake_dir lib/cmake/gw_constants)
install(EXPORT gwConstantsTargets NAMESPACE gw:: DESTINATION "${gw_constants_cmake_dir}")
configure_package_config_file(
    cmake/gw_constantsConfig.cmake.in
    "${CMAKE_CURRENT_BINARY_DIR}/gw_constantsConfig.cmake"
    INSTALL_DESTINATION "${gw_constants_cmake_dir}"
)
write_basic_package_version_file(
    "${CMAKE_CURRENT_BINARY_DIR}/gw_constantsConfigVersion.cmake"
    COMPATIBILITY SameMinorVersion
    ARCH_INDEPENDENT
)
install(
    FILES
        "${CMAKE_CURRENT_BINARY_DIR}/gw_constantsConfig.cmake"
        "${CMAKE_CURRENT_BINARY_DIR}/gw_constantsConfigVersion.cmake"
    DESTINATION "${gw_constants_cmake_dir}"
)
