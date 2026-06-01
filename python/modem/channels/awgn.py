"""AWGN channel model."""

import numpy as np


def add_awgn(signal: np.ndarray, snr_db: float, bits_per_symbol: int = 2) -> np.ndarray:
    """
    Add complex AWGN to a unit-power symbol stream.

    snr_db         — Eb/N0 in dB
    bits_per_symbol — log2(M) for the modulation order
    """
    snr_lin = 10 ** (snr_db / 10.0)
    es_n0 = snr_lin * bits_per_symbol
    sig_power = np.mean(np.abs(signal) ** 2)
    noise_var = sig_power / es_n0
    noise = np.sqrt(noise_var / 2) * (
        np.random.randn(*signal.shape) + 1j * np.random.randn(*signal.shape)
    )
    return signal + noise
