"""Root-raised cosine (RRC) FIR filter design."""

import numpy as np


def rrc_taps(sps: int, rolloff: float, span: int) -> np.ndarray:
    """
    Return RRC FIR filter taps.

    sps     — samples per symbol (oversampling factor)
    rolloff — excess bandwidth factor α ∈ (0, 1]
    span    — filter span in symbols (total length = span*sps + 1)
    """
    n_taps = span * sps + 1
    t = np.arange(-(n_taps // 2), n_taps // 2 + 1) / sps
    h = np.zeros(n_taps)

    for i, ti in enumerate(t):
        if ti == 0.0:
            h[i] = (1 - rolloff + 4 * rolloff / np.pi)
        elif abs(ti) == 1 / (4 * rolloff):
            h[i] = (rolloff / np.sqrt(2)) * (
                (1 + 2 / np.pi) * np.sin(np.pi / (4 * rolloff))
                + (1 - 2 / np.pi) * np.cos(np.pi / (4 * rolloff))
            )
        else:
            num = np.sin(np.pi * ti * (1 - rolloff)) + 4 * rolloff * ti * np.cos(np.pi * ti * (1 + rolloff))
            den = np.pi * ti * (1 - (4 * rolloff * ti) ** 2)
            h[i] = num / den

    h /= np.sqrt(np.sum(h ** 2))
    return h
