cmake_minimum_required(VERSION 3.16)
project(digital_modem_lab VERSION 0.1.0 LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Options
option(BUILD_TESTS      "Build test suite"       ON)
option(BUILD_BENCHMARKS "Build benchmark suite"  OFF)

# Library target (header-only core + compiled sources)
add_library(modem STATIC
    src/mapping/qpsk.cpp
    src/filters/rrc.cpp
    src/channels/awgn.cpp
    src/sync/timing_error.cpp
    src/sync/carrier_recovery.cpp
    src/fec/convolutional.cpp
    src/metrics/ber.cpp
)
target_include_directories(modem PUBLIC include)
target_compile_options(modem PRIVATE -Wall -Wextra -O2)

# Tests
if(BUILD_TESTS)
    include(FetchContent)
    FetchContent_Declare(
        googletest
        URL https://github.com/google/googletest/archive/refs/tags/v1.14.0.zip
    )
    FetchContent_MakeAvailable(googletest)

    enable_testing()

    add_executable(modem_tests
        tests/test_mapping.cpp
        tests/test_filters.cpp
        tests/test_channels.cpp
        tests/test_sync.cpp
        tests/test_fec.cpp
        tests/test_metrics.cpp
    )
    target_link_libraries(modem_tests modem GTest::gtest_main)
    include(GoogleTest)
    gtest_discover_tests(modem_tests)
endif()

# Benchmarks
if(BUILD_BENCHMARKS)
    add_executable(modem_bench benchmarks/bench_main.cpp)
    target_link_libraries(modem_bench modem)
endif()
