# Roadmap (docs mirror)

See the top-level [roadmap.md](../roadmap.md) for the canonical phase-by-phase plan.

For phase philosophy, exit criteria, milestones, and current progress see [phases.md](phases.md).

This file is reserved for detailed milestone notes, decision records, and scope changes that don't belong in the summary roadmap.

## Decision Log

| Date | Decision | Rationale |
|------|----------|-----------|
| 2026-06-01 | Start with QPSK, not BPSK | QPSK is the practical baseline for satellite/terrestrial links; BPSK is a degenerate case easily derived from it |
| 2026-06-01 | Python as primary reference | NumPy/SciPy give fast iteration; results cross-validated against MATLAB |
| 2026-06-01 | C++ before C | C++ allows RAII and templates for cleaner reference; C port focuses on embedded constraints |
