/* Modem C implementation — see include/modem.h */
#include "modem.h"

void qpsk_map(const uint8_t* bits, float* iq_out, size_t num_symbols) {
    /* TODO: implement */
    (void)bits; (void)iq_out; (void)num_symbols;
}

void qpsk_demap(const float* iq_in, uint8_t* bits_out, size_t num_symbols) {
    /* TODO: implement */
    (void)iq_in; (void)bits_out; (void)num_symbols;
}

void rrc_design(float* taps_out, int sps, float rolloff, int span) {
    /* TODO: implement */
    (void)taps_out; (void)sps; (void)rolloff; (void)span;
}
