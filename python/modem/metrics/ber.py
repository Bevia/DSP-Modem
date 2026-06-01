"""BER / SER computation and theoretical bounds."""

import numpy as np
from scipy.special import erfc


def measure_ber(tx_bits: np.ndarray, rx_bits: np.ndarray) -> float:
    tx = np.asarray(tx_bits, dtype=np.uint8)
    rx = np.asarray(rx_bits, dtype=np.uint8)
    if len(tx) != len(rx):
        raise ValueError("tx and rx bit arrays must have equal length")
    return float(np.sum(tx != rx)) / len(tx)


def qpsk_ber_theory(snr_db: np.ndarray) -> np.ndarray:
    """Theoretical BER for Gray-coded QPSK over AWGN: 0.5·erfc(√(Eb/N0))."""
    snr_lin = 10 ** (np.asarray(snr_db) / 10.0)
    return 0.5 * erfc(np.sqrt(snr_lin))
