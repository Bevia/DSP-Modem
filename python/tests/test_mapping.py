"""Unit tests for QPSK symbol mapping."""

import numpy as np
import pytest
from modem.mapping.qpsk import map_bits, demap_symbols


def test_map_demap_roundtrip():
    rng = np.random.default_rng(42)
    bits = rng.integers(0, 2, 1024, dtype=np.uint8)
    symbols = map_bits(bits)
    recovered = demap_symbols(symbols)
    np.testing.assert_array_equal(bits, recovered)


def test_unit_average_power():
    all_bits = np.array([0, 0, 0, 1, 1, 1, 1, 0], dtype=np.uint8)
    symbols = map_bits(all_bits)
    power = np.mean(np.abs(symbols) ** 2)
    assert abs(power - 1.0) < 1e-9


def test_odd_length_raises():
    with pytest.raises(ValueError):
        map_bits(np.array([0, 1, 0], dtype=np.uint8))
