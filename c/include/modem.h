#ifndef MODEM_H
#define MODEM_H

#include <stdint.h>
#include <stddef.h>

#ifdef __cplusplus
extern "C" {
#endif

/* QPSK mapper: maps pairs of bits to I/Q samples (float32, interleaved).
 * bits       — input bit array, length = 2 * num_symbols
 * iq_out     — output float array, length = 2 * num_symbols (I0,Q0,I1,Q1,...)
 * num_symbols — number of output symbols
 */
void qpsk_map(const uint8_t* bits, float* iq_out, size_t num_symbols);

/* QPSK demapper: hard-decision, maps I/Q to bits.
 * iq_in      — input float array, length = 2 * num_symbols
 * bits_out   — output bit array, length = 2 * num_symbols
 * num_symbols — number of input symbols
 */
void qpsk_demap(const float* iq_in, uint8_t* bits_out, size_t num_symbols);

/* RRC filter design.
 * taps_out   — output array, must be pre-allocated to span*sps+1 floats
 * sps        — samples per symbol
 * rolloff    — excess bandwidth factor
 * span       — filter span in symbols
 */
void rrc_design(float* taps_out, int sps, float rolloff, int span);

#ifdef __cplusplus
}
#endif

#endif /* MODEM_H */
