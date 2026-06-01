#!/usr/bin/env python3
"""Generate binary test vectors for cross-language validation."""

import argparse
import json
import struct
from pathlib import Path

import numpy as np


def parse_args():
    p = argparse.ArgumentParser(description="Generate modem test vectors")
    p.add_argument("--modulation", choices=["qpsk", "8psk", "16qam"], default="qpsk")
    p.add_argument("--snr", type=float, default=10.0, help="Eb/N0 in dB")
    p.add_argument("--num_symbols", type=int, default=4096)
    p.add_argument("--rolloff", type=float, default=0.35, help="RRC roll-off factor")
    p.add_argument("--sps", type=int, default=4, help="Samples per symbol")
    p.add_argument("--out", type=Path, default=Path("test_vectors"), help="Output base directory")
    return p.parse_args()


def write_iq_bin(path: Path, iq: np.ndarray):
    """Write complex float32 I/Q as interleaved little-endian floats."""
    interleaved = np.empty(len(iq) * 2, dtype=np.float32)
    interleaved[0::2] = iq.real.astype(np.float32)
    interleaved[1::2] = iq.imag.astype(np.float32)
    path.write_bytes(interleaved.tobytes())


def qpsk_map(bits: np.ndarray) -> np.ndarray:
    """Gray-coded QPSK: 00→+1+j, 01→-1+j, 11→-1-j, 10→+1-j (normalized)."""
    pairs = bits.reshape(-1, 2)
    gray = pairs[:, 0] * 2 + pairs[:, 1]
    lut = np.array([1 + 1j, -1 + 1j, 1 - 1j, -1 - 1j], dtype=complex) / np.sqrt(2)
    return lut[gray]


def main():
    args = parse_args()

    bits = np.random.randint(0, 2, args.num_symbols * 2).astype(np.uint8)

    if args.modulation == "qpsk":
        symbols = qpsk_map(bits)
    else:
        raise NotImplementedError(f"{args.modulation} not yet implemented")

    snr_linear = 10 ** (args.snr / 10.0)
    noise_std = 1.0 / np.sqrt(2 * snr_linear)
    noise = noise_std * (np.random.randn(len(symbols)) + 1j * np.random.randn(len(symbols)))
    received = symbols + noise

    out_dir = args.out / args.modulation / f"snr_{args.snr:.1f}dB"
    out_dir.mkdir(parents=True, exist_ok=True)

    write_iq_bin(out_dir / "tx_symbols.bin", symbols)
    write_iq_bin(out_dir / "rx_symbols.bin", received)
    (out_dir / "tx_bits.bin").write_bytes(bits.tobytes())

    config = {
        "modulation": args.modulation,
        "snr_db": args.snr,
        "num_symbols": args.num_symbols,
        "rolloff": args.rolloff,
        "sps": args.sps,
    }
    (out_dir / "config.json").write_text(json.dumps(config, indent=2))

    print(f"Vectors written to {out_dir}")


if __name__ == "__main__":
    main()
