// Minimal benchmark harness — replace with Google Benchmark when needed.
#include <chrono>
#include <cstdio>
#include <vector>
#include "modem/qpsk.hpp"
#include "modem/awgn.hpp"

int main() {
    constexpr int N = 1 << 20;
    std::vector<uint8_t> bits(N * 2, 0);
    for (int i = 0; i < (int)bits.size(); ++i) bits[i] = i & 1;

    auto t0 = std::chrono::high_resolution_clock::now();
    auto symbols = modem::QPSKMapper::map(bits);
    auto t1 = std::chrono::high_resolution_clock::now();

    double ms = std::chrono::duration<double, std::milli>(t1 - t0).count();
    std::printf("QPSKMapper::map  %d symbols  %.3f ms  (%.1f Msps)\n",
                N, ms, N / ms / 1000.0);
    return 0;
}
