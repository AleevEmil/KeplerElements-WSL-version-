add_executable(kepler_example        main.cpp)
add_executable(first_prediction      first_prediction.cpp)

foreach(ex_target kepler_example first_prediction)
    target_compile_features(${ex_target} PRIVATE cxx_std_20)
    target_link_libraries(${ex_target} PRIVATE OrbitLib)
endforeach()