# Validation Strategy

## Principles

1. **Theory first** — every BER result must be compared to the closed-form theoretical bound.
2. **Cross-language agreement** — Python, MATLAB, C++, and C must produce bit-exact or near-exact output from identical test vectors.
3. **Regression via test vectors** — golden vectors are checked into `test_vectors/` and must not change without an explicit, reviewed update.

## Validation Levels

| Level | What is checked | Tool |
|-------|----------------|------|
| Unit | Individual block (mapper, filter, channel) | `pytest` / Google Test |
| Integration | Full chain BER vs theory | `python/scripts/validate_ber.py` |
| Cross-language | C++/C output matches Python reference | `tools/compare_cpp_output.py` |
| Regression | Committed test vectors unchanged | CI golden-vector check |

## BER Acceptance Criteria

- QPSK AWGN: measured BER within ±0.5 dB of `erfc(sqrt(Eb/N0))` at BER = 1e-4
- Coded BER: within ±0.3 dB of theoretical coding gain at BER = 1e-5

## Tolerance for Cross-Language Comparison

| Signal | Max RMS error |
|--------|--------------|
| Filter output | 1e-6 (relative to signal RMS) |
| Symbol decisions | 0 errors (bit-exact) |
| BER | ±0.1 dB |

## Test Vector Naming Convention

```
test_vectors/<subsystem>/<scenario>_<snr>dB_<extra_params>/
  input.bin       # complex float32 I/Q
  config.json     # scenario parameters
  expected.bin    # expected complex float32 output (if applicable)
  expected_bits.bin # expected decoded bits (if applicable)
```

## Continuous Integration

- Run `pytest python/tests/` on every commit
- Run `ctest` in `cpp/build/` on every commit
- Golden-vector comparison runs nightly
