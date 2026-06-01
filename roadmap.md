# Project Roadmap

## Phase 1 — QPSK Baseline (Weeks 1–3)
- [ ] Gray-coded QPSK symbol mapper / demapper (Python)
- [ ] AWGN channel model
- [ ] BER vs Eb/N0 curve validated against theoretical bound
- [ ] MATLAB prototype: `matlab/qpsk_basic/` and `matlab/awgn_ber/`
- [ ] Test vectors: `test_vectors/qpsk/` and `test_vectors/awgn/`

## Phase 2 — RRC Filtering (Weeks 4–5)
- [ ] Root-raised cosine filter design (Python, MATLAB)
- [ ] Matched filter pair (Tx + Rx)
- [ ] ISI verification with eye diagrams
- [ ] Test vectors: `test_vectors/rrc/`
- [ ] Reports: `reports/eye_diagrams/`, `reports/spectra/`

## Phase 3 — Channel Impairments (Weeks 6–7)
- [ ] Phase noise model
- [ ] Frequency offset model
- [ ] IQ imbalance model
- [ ] Test vectors: `test_vectors/impairments/`

## Phase 4 — Synchronization (Weeks 8–10)
- [ ] Mueller-Müller timing error detector
- [ ] Gardner timing error detector
- [ ] Costas loop carrier phase recovery
- [ ] MATLAB: `matlab/timing_recovery/`, `matlab/carrier_recovery/`

## Phase 5 — FEC (Weeks 11–13)
- [ ] Convolutional encoder / Viterbi decoder
- [ ] Reed-Solomon (optional)
- [ ] Coded BER curves
- [ ] Test vectors: `test_vectors/fec/`

## Phase 6 — C++ Port (Weeks 14–17)
- [ ] Port Python reference to C++ (header-only where possible)
- [ ] CMake build system
- [ ] Google Test suite
- [ ] Benchmark harness: `cpp/benchmarks/`
- [ ] Cross-language output comparison via `tools/compare_cpp_output.py`

## Phase 7 — C Embedded Port (Weeks 18–20)
- [ ] Fixed-point arithmetic where applicable
- [ ] No dynamic allocation
- [ ] Validation against test vectors

## Phase 8 — Reporting & Documentation (Ongoing)
- [ ] Automated report generation: `tools/plot_results.py`
- [ ] Architecture document
- [ ] Validation strategy document
