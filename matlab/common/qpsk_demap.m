function bits = qpsk_demap(symbols)
% Hard-decision QPSK demapper.
i_bit = real(symbols) < 0;
q_bit = imag(symbols) < 0;
msb = xor(i_bit, q_bit);
bits = reshape([msb; q_bit], 1, []);
end
