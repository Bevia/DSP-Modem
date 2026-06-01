# Phase Structure and Methodology

## Phase vs. Step — the governing boundary

A **phase** groups steps that share the same *kind* of uncertainty. You do not open the next phase until the exit criterion of the current one is evidenced on disk — a plot in `reports/` or a vector in `test_vectors/`. You cross the boundary on evidence, not on feeling.

A **step** is a single, testable building block inside a phase. Each step produces something runnable and verifiable before the next step begins.

## Phase 0 — Spec lock (complete)

No code. Pure specification. The deliverable is a locked set of decisions:

- Modulation: QPSK, uncoded
- Channel: AWGN
- Pulse shaping: Root-raised cosine, α = 0.35, samples-per-symbol = 8
- Metrics: BER vs Eb/N0, EVM, eye diagram, PSD
- Conventions: unit-energy symbols, Eb/N0 (not Es/N0), shared test vectors, Python as arbiter

**Phase 0 is complete.** All decisions above are locked.

## Full phase map

| Phase | What it is | Steps | Exit criterion (Milestone) | Status |
|-------|-----------|-------|---------------------------|--------|
| **Phase 0** | Define the modem target (spec only, no code) | — | Spec locked | ✅ Done |
| **Phase 1** | Floating-point reference / golden model | 1–3 | M1: BER matches QPSK theory · M2: clean eye/spectrum, zero BER at no-noise | 🔵 In progress (Step 1) |
| **Phase 2** | Receiver impairments, one at a time (no correction yet) | 4–8 | M3: BER/EVM degradation quantified per impairment | ⬜ |
| **Phase 3** | Synchronization (matched filter, timing & carrier recovery) | 9–11 | M4: constellation/BER improve before vs after correction | ⬜ |
| **Phase 4** | Coding & interleaving (conv, Viterbi, interleaver, RS) | 12–15 | M5: coding gain demonstrated | ⬜ |
| **Phase 5** | QPSK → 16-QAM + RF impairments | 16–17 | M6: QPSK vs 16-QAM compared | ⬜ |
| **Phase 6** | Implementation path: reference → C/C++ → fixed-point → DSP/FPGA/SoC | Stages A–D | M7–M9: port matches, fixed-point delta quantified, partitioning decided | ⬜ |

## Phase 1 in detail — Floating-point reference

### Step 1 — Bits ↔ symbols (current step)

Gray-coded QPSK mapper and demapper. Verified when both Python and MATLAB produce the four constellation points and zero round-trip bit errors.

### Step 2 — AWGN channel

Add complex Gaussian noise scaled from Eb/N0. Build the BER counter. Sweep 0–9 dB and overlay measured BER on the theoretical curve `Q(√(2·Eb/N0))`.

**→ Milestone 1:** measured BER matches theory across the sweep.

### Step 3 — Pulse shaping

RRC Tx filter + matched RRC Rx filter. Upsample, filter, downsample. Verify with eye diagram and power spectral density plot.

**→ Milestone 2:** clean eye opening + zero BER at no-noise / correct timing. Phase 1 closes here.

## How to proceed from Phase 1

1. **Close Step 1** — confirm the Python generator and the MATLAB script both run and print the four points with zero round-trip errors.
2. **Build Step 2** — AWGN channel and first BER-vs-Eb/N0 curve (Python + MATLAB, same shared bit sequence).
3. **Build Step 3** — pulse shaping, eye diagram, spectrum.
4. Gate on Milestone 2 evidence before opening Phase 2.
