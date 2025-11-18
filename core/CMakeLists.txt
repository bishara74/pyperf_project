cmake_minimum_required(VERSION 3.14)
project(pyperf_core)

find_package(pybind11 REQUIRED)

pybind11_add_module(pyperf_core pybind_wrapper.cpp calculator.cpp)