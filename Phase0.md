## Phase 0 — Modem Target Definition

| Parameter | Value | Notes |
|---|---|---|
| Modulation | QPSK, Gray-coded | 2 bits/symbol |
| Channel | AWGN only | No fading, multipath, or impairments yet |
| Pulse shaping | RRC, Tx + matched Rx | Raised-cosine overall response |
| Roll-off α | 0.35 | Initial practical value |
| Samples/symbol (sps) | 8 | Oversampling for clean eye/spectrum |
| RRC span | 8 symbols | 65 taps at sps = 8 |
| Coding | None, uncoded | Convolutional + Viterbi deferred to Phase 4 |
| Symbol rate Rs | Normalized to 1 | Absolute rate is irrelevant until Stage C/D |
| Sample rate Fs | sps × Rs = 8 | With Rs = 1 and sps = 8 |
| Eb/N0 sweep | 0 → 10 dB, 1 dB steps | Used for BER curve |
| Metrics | BER, constellation, spectrum/PSD, eye diagram | Initial validation outputs |
| Reference model | Python | Canonical floating-point reference |
| Cross-check model | MATLAB | Algorithm exploration and sanity checks |
| Implementation model | C/C++ | Validated later against Python test vectors |
