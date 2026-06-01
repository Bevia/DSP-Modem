#pragma once
#include <complex>
#include <cstdint>
#include <vector>

namespace modem {

/// Add complex AWGN to a symbol vector.
/// snr_db          — Eb/N0 in dB
/// bits_per_symbol — log2(M) for the modulation order
/// seed            — RNG seed (0 = non-deterministic)
std::vector<std::complex<float>> add_awgn(
    const std::vector<std::complex<float>>& signal,
    float snr_db,
    int bits_per_symbol = 2,
    uint64_t seed = 0);

} // namespace modem
