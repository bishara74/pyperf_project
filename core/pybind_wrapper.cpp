#include <pybind11/pybind11.h>

long long fib(int n);

namespace py = pybind11;


PYBIND11_MODULE(pyperf_core, m) {
    m.doc() = "PyPerf high-speed C++ core";
    m.def("fib", &fib, "Calculates the Nth Fibonacci number");
}