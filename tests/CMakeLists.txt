find_package(GTest REQUIRED)
include(GoogleTest)


add_executable(propagate_test test_propagate.cpp)
target_compile_features(propagate_test PRIVATE cxx_std_20)
target_link_libraries(propagate_test PRIVATE OrbitLib GTest::gtest_main)

# Регистрация тестов в CTest
gtest_discover_tests(propagate_test)