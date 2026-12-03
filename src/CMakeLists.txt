add_library(${PROJECT_NAME} STATIC 
    KepToRV.cpp 
    KepToRV.hpp 
    RVToKep.cpp 
    RVToKep.hpp 
    KeplerElements.hpp
    KeplerSolver.cpp
    KeplerSolver.hpp
    OrbitPredict.cpp
    OrbitPredict.hpp
    2-nd_zonal_harmonic.hpp
    2-nd_zonal_harmonic.cpp
)

if(CMAKE_CXX_COMPILER_ID STREQUAL "GNU" OR CMAKE_CXX_COMPILER_ID STREQUAL "Clang")
    add_compile_options(-Wall -Wextra -Wpedantic -Werror -g)
endif()

target_compile_features(${PROJECT_NAME} PRIVATE cxx_std_20)

target_link_libraries(${PROJECT_NAME} PUBLIC Eigen3::Eigen)
target_include_directories(${PROJECT_NAME} PUBLIC ${CMAKE_CURRENT_SOURCE_DIR})