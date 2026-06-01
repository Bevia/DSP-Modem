#pragma once
#include <vector>

namespace modem {

/// Design a root-raised cosine FIR filter.
/// sps     — samples per symbol
/// rolloff — excess bandwidth α ∈ (0, 1]
/// span    — filter span in symbols
std::vector<float> rrc_taps(int sps, float rolloff, int span);

} // namespace modem
