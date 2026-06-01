# Digital Modem Lab

A multi-language DSP modem implementation and validation suite covering QPSK modulation, RRC filtering, channel modeling, synchronization, and forward error correction.

## Structure

| Directory | Language | Purpose |
|-----------|----------|---------|
| `python/` | Python | Reference implementation, notebooks, and test vector generation |
| `matlab/` | MATLAB/Octave | Algorithm prototyping and visualization |
| `cpp/` | C++ | High-performance implementation |
| `c/` | C | Embedded-target implementation |
| `test_vectors/` | — | Golden reference I/Q data and expected outputs |
| `reports/` | — | Generated plots: BER curves, constellations, spectra, eye diagrams |
| `tools/` | Python | Utility scripts for vector generation and cross-language comparison |
| `docs/` | — | Architecture, roadmap, and validation strategy |

## Quick Start

### Python
```bash
cd python
pip install -r requirements.txt
pytest tests/
```

### C++
```bash
cd cpp
cmake -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build
ctest --test-dir build
```

### Generate Test Vectors
```bash
python tools/generate_vectors.py --modulation qpsk --snr 10 --out test_vectors/
```

## Modulation Schemes
- QPSK (primary target)
- 8-PSK, 16-QAM (planned)

## Key Features
- Gray-coded symbol mapping
- Root-raised cosine (RRC) matched filtering
- AWGN / phase noise / frequency offset channel models
- Mueller-Müller and Gardner timing error detectors
- Costas loop carrier phase recovery
- BER vs Eb/N0 validation against theory
