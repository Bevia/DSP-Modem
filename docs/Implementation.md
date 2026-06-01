# Implementation Status

Track progress here as each file and module is built out. Update the Status column as work moves forward.

**Status key:** `[ ]` Not started · `[~]` In progress · `[x]` Complete · `[-]` Deferred

---

## docs/

| File | Description | Status |
|------|-------------|--------|
| [architecture.md](architecture.md) | System block diagram, data formats, cross-language flow | `[x]` |
| [validation_strategy.md](validation_strategy.md) | BER acceptance criteria, tolerance tables, CI plan | `[x]` |
| [roadmap.md](roadmap.md) | Phase-by-phase milestone notes and decision log | `[x]` |
| [Implementation.md](Implementation.md) | This file — implementation status tracker | `[x]` |

---

## python/modem/

### mapping/
| File | Description | Status |
|------|-------------|--------|
| `__init__.py` | Package init | `[x]` |
| [mapping/qpsk.py](../python/modem/mapping/qpsk.py) | Gray-coded QPSK mapper and hard-decision demapper | `[x]` |
| `mapping/8psk.py` | Gray-coded 8-PSK mapper / demapper | `[ ]` |
| `mapping/qam16.py` | 16-QAM mapper / demapper | `[ ]` |

### filters/
| File | Description | Status |
|------|-------------|--------|
| `__init__.py` | Package init | `[x]` |
| [filters/rrc.py](../python/modem/filters/rrc.py) | Root-raised cosine FIR tap design | `[x]` |
| `filters/matched.py` | Matched filter application (convolve + downsample) | `[ ]` |

### channels/
| File | Description | Status |
|------|-------------|--------|
| `__init__.py` | Package init | `[x]` |
| [channels/awgn.py](../python/modem/channels/awgn.py) | AWGN channel model (Eb/N0 parameterized) | `[x]` |
| `channels/phase_noise.py` | Wiener process phase noise model | `[ ]` |
| `channels/freq_offset.py` | Constant / linear frequency offset | `[ ]` |
| `channels/iq_imbalance.py` | I/Q amplitude and phase mismatch | `[ ]` |

### sync/
| File | Description | Status |
|------|-------------|--------|
| `__init__.py` | Package init | `[x]` |
| `sync/timing_error.py` | Mueller-Müller and Gardner timing error detectors | `[ ]` |
| `sync/carrier_recovery.py` | Costas loop, decision-directed PLL | `[ ]` |

### fec/
| File | Description | Status |
|------|-------------|--------|
| `__init__.py` | Package init | `[x]` |
| `fec/convolutional.py` | Convolutional encoder + Viterbi decoder (rate 1/2, K=7) | `[ ]` |
| `fec/reed_solomon.py` | Reed-Solomon encoder / decoder | `[ ]` |

### metrics/
| File | Description | Status |
|------|-------------|--------|
| `__init__.py` | Package init | `[x]` |
| [metrics/ber.py](../python/modem/metrics/ber.py) | BER / SER measurement and QPSK theoretical bound | `[x]` |
| `metrics/evm.py` | Error Vector Magnitude | `[ ]` |
| `metrics/snr.py` | SNR estimation | `[ ]` |

---

## python/tests/

| File | Description | Status |
|------|-------------|--------|
| `__init__.py` | Package init | `[x]` |
| [tests/test_mapping.py](../python/tests/test_mapping.py) | Roundtrip, unit power, error handling for QPSK mapper | `[x]` |
| [tests/test_ber.py](../python/tests/test_ber.py) | Integration: measured BER vs theory (QPSK AWGN) | `[x]` |
| `tests/test_filters.py` | RRC tap energy, symmetry, matched-filter ISI | `[ ]` |
| `tests/test_channels.py` | AWGN noise power, phase noise PSD, freq offset | `[ ]` |
| `tests/test_sync.py` | Timing / carrier recovery lock and residual error | `[ ]` |
| `tests/test_fec.py` | Encoder / decoder roundtrip, coding gain | `[ ]` |
| `tests/test_metrics.py` | EVM, SNR estimator accuracy | `[ ]` |

---

## python/notebooks/

| File | Description | Status |
|------|-------------|--------|
| `01_qpsk_intro.ipynb` | QPSK constellation and symbol mapping walkthrough | `[ ]` |
| `02_rrc_filter.ipynb` | RRC design, eye diagrams, ISI demonstration | `[ ]` |
| `03_ber_curves.ipynb` | BER vs Eb/N0 — measured vs theory | `[ ]` |
| `04_impairments.ipynb` | Phase noise, freq offset, IQ imbalance effects | `[ ]` |
| `05_synchronization.ipynb` | Timing and carrier recovery loop demos | `[ ]` |

---

## python/scripts/

| File | Description | Status |
|------|-------------|--------|
| `validate_ber.py` | End-to-end BER sweep and theory comparison script | `[ ]` |
| `sweep_impairments.py` | BER vs impairment level (phase noise, freq offset) | `[ ]` |

---

## matlab/

| File | Description | Status |
|------|-------------|--------|
| [qpsk_basic/qpsk_sim.m](../matlab/qpsk_basic/qpsk_sim.m) | QPSK BER simulation with theory comparison | `[x]` |
| `awgn_ber/ber_sweep.m` | BER vs Eb/N0 sweep and plot | `[ ]` |
| [rrc_filters/rrc_demo.m](../matlab/rrc_filters/rrc_demo.m) | RRC filter design and eye diagram | `[x]` |
| `impairments/phase_noise_demo.m` | Phase noise effect on constellation | `[ ]` |
| `impairments/freq_offset_demo.m` | Frequency offset effect on BER | `[ ]` |
| `timing_recovery/mueller_muller.m` | Mueller-Müller TED simulation | `[ ]` |
| `timing_recovery/gardner.m` | Gardner TED simulation | `[ ]` |
| `carrier_recovery/costas_loop.m` | Costas loop carrier phase recovery | `[ ]` |
| [common/qpsk_map.m](../matlab/common/qpsk_map.m) | Gray-coded QPSK mapper | `[x]` |
| [common/qpsk_demap.m](../matlab/common/qpsk_demap.m) | Hard-decision QPSK demapper | `[x]` |
| [common/awgn_channel.m](../matlab/common/awgn_channel.m) | AWGN channel utility | `[x]` |
| [common/rrc_filter.m](../matlab/common/rrc_filter.m) | RRC FIR filter design | `[x]` |

---

## cpp/

| File | Description | Status |
|------|-------------|--------|
| [CMakeLists.txt](../cpp/CMakeLists.txt) | CMake build system (library + GoogleTest + benchmarks) | `[x]` |
| [include/modem/qpsk.hpp](../cpp/include/modem/qpsk.hpp) | QPSK mapper/demapper interface | `[x]` |
| [include/modem/rrc.hpp](../cpp/include/modem/rrc.hpp) | RRC filter design interface | `[x]` |
| [include/modem/awgn.hpp](../cpp/include/modem/awgn.hpp) | AWGN channel interface | `[x]` |
| `include/modem/sync.hpp` | Timing and carrier recovery interfaces | `[ ]` |
| `include/modem/fec.hpp` | FEC encoder / decoder interfaces | `[ ]` |
| `include/modem/metrics.hpp` | BER / EVM measurement interfaces | `[ ]` |
| [src/qpsk.cpp](../cpp/src/qpsk.cpp) | QPSK implementation | `[ ]` |
| [src/rrc.cpp](../cpp/src/rrc.cpp) | RRC filter implementation | `[ ]` |
| [src/awgn.cpp](../cpp/src/awgn.cpp) | AWGN channel implementation | `[ ]` |
| `src/sync.cpp` | Timing / carrier recovery implementation | `[ ]` |
| `src/fec.cpp` | FEC implementation | `[ ]` |
| `src/metrics.cpp` | Metrics implementation | `[ ]` |
| [tests/test_mapping.cpp](../cpp/tests/test_mapping.cpp) | GoogleTest: QPSK mapper | `[ ]` |
| [tests/test_filters.cpp](../cpp/tests/test_filters.cpp) | GoogleTest: RRC filter | `[ ]` |
| [tests/test_channels.cpp](../cpp/tests/test_channels.cpp) | GoogleTest: AWGN channel | `[ ]` |
| [tests/test_sync.cpp](../cpp/tests/test_sync.cpp) | GoogleTest: synchronization | `[ ]` |
| [tests/test_fec.cpp](../cpp/tests/test_fec.cpp) | GoogleTest: FEC | `[ ]` |
| [tests/test_metrics.cpp](../cpp/tests/test_metrics.cpp) | GoogleTest: metrics | `[ ]` |
| [benchmarks/bench_main.cpp](../cpp/benchmarks/bench_main.cpp) | Throughput benchmark harness | `[x]` |

---

## c/

| File | Description | Status |
|------|-------------|--------|
| [include/modem.h](../c/include/modem.h) | C API: qpsk_map, qpsk_demap, rrc_design | `[x]` |
| [src/modem.c](../c/src/modem.c) | C implementation stubs | `[ ]` |
| [tests/test_modem.c](../c/tests/test_modem.c) | C test harness | `[ ]` |
| `src/fec.c` | FEC (fixed-point, no dynamic alloc) | `[ ]` |
| `src/sync.c` | Timing / carrier recovery (fixed-point) | `[ ]` |

---

## test_vectors/

| Directory | Contents | Status |
|-----------|----------|--------|
| `qpsk/` | QPSK tx/rx symbol bins + config JSON | `[ ]` |
| `rrc/` | RRC filter input/output bins | `[ ]` |
| `awgn/` | AWGN channel input/output bins at various Eb/N0 | `[ ]` |
| `impairments/` | Phase noise, freq offset, IQ imbalance vectors | `[ ]` |
| `fec/` | Coded / decoded bit vectors | `[ ]` |
| `expected_outputs/` | Golden reference outputs for regression CI | `[ ]` |

---

## reports/

| Directory | Contents | Status |
|-----------|----------|--------|
| `ber_curves/` | BER vs Eb/N0 plots (SVG/PNG) | `[ ]` |
| `constellations/` | Constellation scatter plots | `[ ]` |
| `spectra/` | Power spectral density plots | `[ ]` |
| `eye_diagrams/` | Eye diagram plots | `[ ]` |

---

## tools/

| File | Description | Status |
|------|-------------|--------|
| [tools/generate_vectors.py](../tools/generate_vectors.py) | Generate binary test vectors (QPSK, configurable SNR) | `[x]` |
| [tools/compare_cpp_output.py](../tools/compare_cpp_output.py) | Cross-language output comparison (IQ or bits) | `[x]` |
| [tools/plot_results.py](../tools/plot_results.py) | BER curves, constellations, spectra, eye diagrams | `[x]` |

---

## Root

| File | Description | Status |
|------|-------------|--------|
| [README.md](../README.md) | Project overview, quick-start, feature list | `[x]` |
| [roadmap.md](../roadmap.md) | 8-phase implementation roadmap with checkboxes | `[x]` |
| [.vscode/settings.json](../.vscode/settings.json) | Editor, Python, C++, CMake settings | `[x]` |
| [.vscode/tasks.json](../.vscode/tasks.json) | Build, test, generate-vectors, plot tasks | `[x]` |
| [.vscode/extensions.json](../.vscode/extensions.json) | Recommended VS Code extensions | `[x]` |
| [.cursor/rules/modem.mdc](../.cursor/rules/modem.mdc) | Cursor AI project conventions | `[x]` |
