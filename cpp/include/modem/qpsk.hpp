#pragma once
#include <complex>
#include <cstdint>
#include <vector>

namespace modem {

/// Gray-coded QPSK constellation (normalized to unit average power).
/// Bit pair MSB=b0, LSB=b1 → index = 2*b0 + b1
///   00 → +1+j   01 → -1+j   11 → -1-j   10 → +1-j  (divided by √2)
class QPSKMapper {
public:
    static constexpr int BITS_PER_SYMBOL = 2;

    /// Map a bit vector (even length) to QPSK symbols.
    static std::vector<std::complex<float>> map(const std::vector<uint8_t>& bits);

    /// Hard-decision demap QPSK symbols to bits.
    static std::vector<uint8_t> demap(const std::vector<std::complex<float>>& symbols);
};

} // namespace modem
