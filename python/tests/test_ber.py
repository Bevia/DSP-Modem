"""Integration test: measured BER vs theory for QPSK over AWGN."""

import numpy as np
from modem.mapping.qpsk import map_bits, demap_symbols
from modem.channels.awgn import add_awgn
from modem.metrics.ber import measure_ber, qpsk_ber_theory


def test_ber_within_half_db_of_theory():
    rng = np.random.default_rng(0)
    snr_db = 8.0
    n_bits = 200_000
    bits = rng.integers(0, 2, n_bits, dtype=np.uint8)
    symbols = map_bits(bits)
    rx = add_awgn(symbols, snr_db, bits_per_symbol=2)
    rx_bits = demap_symbols(rx)
    ber_meas = measure_ber(bits, rx_bits)
    ber_th = float(qpsk_ber_theory(snr_db))
    # Allow ±0.5 dB — accounts for finite sample variance
    ratio = ber_meas / ber_th
    assert 0.5 < ratio < 2.0, f"BER ratio {ratio:.3f} outside 0.5 dB window (meas={ber_meas:.4e}, th={ber_th:.4e})"
