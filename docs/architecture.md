# Architecture

## Transmit Chain

```
Bits → [Symbol Mapper] → [Pulse Shaping (RRC Tx)] → [Channel] → [MF (RRC Rx)] → [Timing Recovery] → [Carrier Recovery] → [Symbol Demapper] → Bits
```

### Symbol Mapper (`python/modem/mapping/`)
- Input: bit stream
- Output: complex baseband symbols
- Implements Gray-coded QPSK constellation

### Pulse Shaping (`python/modem/filters/`)
- Root-raised cosine (RRC) filter, configurable roll-off factor α and span
- Applied at Tx (shaping) and Rx (matched filter)

### Channel Models (`python/modem/channels/`)
- `awgn.py` — additive white Gaussian noise, parameterized by Eb/N0
- `phase_noise.py` — Wiener process phase noise
- `freq_offset.py` — constant / linear frequency offset
- `iq_imbalance.py` — amplitude and phase mismatch between I and Q rails

### Synchronization (`python/modem/sync/`)
- `timing_error.py` — Mueller-Müller and Gardner TED
- `carrier_recovery.py` — Costas loop, decision-directed PLL

### FEC (`python/modem/fec/`)
- `convolutional.py` — encoder and Viterbi decoder
- Rate 1/2, constraint length 7 (NASA standard polynomials)

### Metrics (`python/modem/metrics/`)
- `ber.py` — BER/SER computation
- `evm.py` — Error Vector Magnitude
- `snr.py` — SNR estimation

## Cross-Language Validation Flow

```
Python (generate_vectors.py)
  → test_vectors/<scenario>/input.bin + config.json
      → C++ / C implementation
          → output.bin
              → compare_cpp_output.py
                  → pass/fail + delta report
```

## File Format Conventions

- Binary I/Q: interleaved float32, little-endian (`IQIQIQ...`)
- Config: JSON with keys `sample_rate`, `symbol_rate`, `modulation`, `snr_db`, `rolloff`
- Reports: PNG at 150 dpi minimum, SVG preferred for BER curves
