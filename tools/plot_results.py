#!/usr/bin/env python3
"""Generate BER curves, constellation plots, spectra, and eye diagrams from reports data."""

import argparse
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.special import erfc


def plot_ber_curve(snr_db: np.ndarray, ber_measured: np.ndarray, out_path: Path, label: str = "Measured"):
    snr_lin = 10 ** (snr_db / 10.0)
    ber_theory = 0.5 * erfc(np.sqrt(snr_lin))

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.semilogy(snr_db, ber_theory, "k--", label="Theory (QPSK AWGN)")
    ax.semilogy(snr_db, ber_measured, "o-", label=label)
    ax.set_xlabel("Eb/N0 (dB)")
    ax.set_ylabel("BER")
    ax.set_title("BER vs Eb/N0")
    ax.legend()
    ax.grid(True, which="both", alpha=0.3)
    ax.set_ylim([1e-6, 1.0])
    fig.tight_layout()
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    print(f"BER curve saved: {out_path}")


def plot_constellation(symbols: np.ndarray, out_path: Path, title: str = "Constellation"):
    fig, ax = plt.subplots(figsize=(5, 5))
    ax.scatter(symbols.real, symbols.imag, s=1, alpha=0.3)
    ax.axhline(0, color="gray", linewidth=0.5)
    ax.axvline(0, color="gray", linewidth=0.5)
    ax.set_aspect("equal")
    ax.set_title(title)
    ax.set_xlabel("I")
    ax.set_ylabel("Q")
    fig.tight_layout()
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    print(f"Constellation saved: {out_path}")


def plot_spectrum(signal: np.ndarray, fs: float, out_path: Path, title: str = "Power Spectral Density"):
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.psd(signal, NFFT=1024, Fs=fs, window=np.blackman(1024))
    ax.set_title(title)
    fig.tight_layout()
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    print(f"Spectrum saved: {out_path}")


def plot_eye_diagram(signal: np.ndarray, sps: int, out_path: Path, num_traces: int = 200):
    samples_per_eye = 2 * sps
    n_traces = min(num_traces, len(signal) // samples_per_eye)
    fig, ax = plt.subplots(figsize=(6, 4))
    for i in range(n_traces):
        chunk = signal[i * sps: i * sps + samples_per_eye]
        ax.plot(chunk.real, color="blue", alpha=0.05, linewidth=0.5)
    ax.set_title("Eye Diagram")
    ax.set_xlabel("Sample")
    ax.set_ylabel("Amplitude")
    fig.tight_layout()
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    print(f"Eye diagram saved: {out_path}")


def main():
    p = argparse.ArgumentParser(description="Plot modem results")
    p.add_argument("--ber-csv", type=Path, help="CSV with columns snr_db,ber for BER curve")
    p.add_argument("--const-bin", type=Path, help="IQ float32 binary for constellation")
    p.add_argument("--spectrum-bin", type=Path, help="IQ float32 binary for spectrum")
    p.add_argument("--eye-bin", type=Path, help="Real float32 binary for eye diagram")
    p.add_argument("--sps", type=int, default=4)
    p.add_argument("--fs", type=float, default=1.0)
    p.add_argument("--out-dir", type=Path, default=Path("reports"))
    args = p.parse_args()

    args.out_dir.mkdir(parents=True, exist_ok=True)

    if args.ber_csv:
        data = np.loadtxt(args.ber_csv, delimiter=",", skiprows=1)
        plot_ber_curve(data[:, 0], data[:, 1], args.out_dir / "ber_curves" / "ber.svg")

    if args.const_bin:
        raw = np.frombuffer(args.const_bin.read_bytes(), dtype=np.float32)
        iq = raw[0::2] + 1j * raw[1::2]
        plot_constellation(iq, args.out_dir / "constellations" / "constellation.png")

    if args.spectrum_bin:
        raw = np.frombuffer(args.spectrum_bin.read_bytes(), dtype=np.float32)
        iq = raw[0::2] + 1j * raw[1::2]
        plot_spectrum(iq, args.fs, args.out_dir / "spectra" / "spectrum.png")

    if args.eye_bin:
        signal = np.frombuffer(args.eye_bin.read_bytes(), dtype=np.float32)
        plot_eye_diagram(signal, args.sps, args.out_dir / "eye_diagrams" / "eye.png")


if __name__ == "__main__":
    main()
