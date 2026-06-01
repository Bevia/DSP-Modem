#!/usr/bin/env python3
"""Compare C++/C output binary against Python reference test vectors."""

import argparse
import struct
from pathlib import Path

import numpy as np


def read_iq_bin(path: Path) -> np.ndarray:
    """Read interleaved float32 I/Q file into complex128 array."""
    raw = np.frombuffer(path.read_bytes(), dtype=np.float32)
    return raw[0::2].astype(np.float64) + 1j * raw[1::2].astype(np.float64)


def read_bits_bin(path: Path) -> np.ndarray:
    return np.frombuffer(path.read_bytes(), dtype=np.uint8)


def compare_iq(ref: np.ndarray, dut: np.ndarray, tol_rms: float = 1e-5) -> bool:
    if len(ref) != len(dut):
        print(f"  Length mismatch: ref={len(ref)}, dut={len(dut)}")
        return False
    rms_err = np.sqrt(np.mean(np.abs(ref - dut) ** 2))
    sig_rms = np.sqrt(np.mean(np.abs(ref) ** 2))
    rel_err = rms_err / (sig_rms + 1e-12)
    print(f"  RMS error (absolute): {rms_err:.3e}")
    print(f"  RMS error (relative): {rel_err:.3e}  [tolerance: {tol_rms:.3e}]")
    return rel_err <= tol_rms


def compare_bits(ref: np.ndarray, dut: np.ndarray) -> bool:
    if len(ref) != len(dut):
        print(f"  Length mismatch: ref={len(ref)}, dut={len(dut)}")
        return False
    mismatches = int(np.sum(ref != dut))
    ber = mismatches / len(ref)
    print(f"  Bit errors: {mismatches}/{len(ref)}  BER={ber:.3e}")
    return mismatches == 0


def main():
    p = argparse.ArgumentParser(description="Cross-language output comparison")
    p.add_argument("vector_dir", type=Path, help="Test vector directory")
    p.add_argument("dut_output", type=Path, help="DUT output .bin file")
    p.add_argument("--type", choices=["iq", "bits"], default="iq")
    p.add_argument("--ref-file", type=str, default=None, help="Reference file name inside vector_dir")
    p.add_argument("--tol", type=float, default=1e-5, help="Relative RMS tolerance (IQ mode)")
    args = p.parse_args()

    ref_name = args.ref_file or ("rx_symbols.bin" if args.type == "iq" else "tx_bits.bin")
    ref_path = args.vector_dir / ref_name

    print(f"Reference : {ref_path}")
    print(f"DUT output: {args.dut_output}")

    if args.type == "iq":
        ref = read_iq_bin(ref_path)
        dut = read_iq_bin(args.dut_output)
        passed = compare_iq(ref, dut, tol_rms=args.tol)
    else:
        ref = read_bits_bin(ref_path)
        dut = read_bits_bin(args.dut_output)
        passed = compare_bits(ref, dut)

    print(f"\nResult: {'PASS' if passed else 'FAIL'}")
    raise SystemExit(0 if passed else 1)


if __name__ == "__main__":
    main()
