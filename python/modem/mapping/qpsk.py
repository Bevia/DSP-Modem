"""Gray-coded QPSK symbol mapper and demapper."""

import numpy as np

# Gray-coded QPSK constellation (normalized to unit average power)
# Bit pair → symbol:  00→+1+j  01→-1+j  11→-1-j  10→+1-j
_LUT = np.array([1 + 1j, -1 + 1j, -1 - 1j, 1 - 1j], dtype=complex) / np.sqrt(2)
_INV = {0: 0b00, 1: 0b01, 2: 0b11, 3: 0b10}  # constellation index → bit pair


def map_bits(bits: np.ndarray) -> np.ndarray:
    """Map a bit array (length must be even) to QPSK symbols."""
    bits = np.asarray(bits, dtype=np.uint8)
    if bits.ndim != 1 or len(bits) % 2 != 0:
        raise ValueError("bits must be a 1-D array of even length")
    pairs = bits.reshape(-1, 2)
    gray_idx = pairs[:, 0] * 2 + pairs[:, 1]
    return _LUT[gray_idx]


def demap_symbols(symbols: np.ndarray) -> np.ndarray:
    """Hard-decision demap QPSK symbols to bits."""
    symbols = np.asarray(symbols)
    i_bit = (symbols.real < 0).astype(np.uint8)
    q_bit = (symbols.imag < 0).astype(np.uint8)
    # Reverse Gray mapping
    bits = np.empty(len(symbols) * 2, dtype=np.uint8)
    bits[0::2] = i_bit ^ q_bit   # MSB
    bits[1::2] = q_bit            # LSB
    return bits
