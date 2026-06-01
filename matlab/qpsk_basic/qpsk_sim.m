% QPSK basic simulation — Gray-coded, AWGN channel
% Validates BER against theoretical curve.

clear; clc; close all;

SNR_DB = 0:2:14;
N_BITS = 200000;

ber_meas = zeros(size(SNR_DB));
ber_th   = 0.5 * erfc(sqrt(10.^(SNR_DB/10)));

for k = 1:length(SNR_DB)
    bits = randi([0 1], 1, N_BITS);
    symbols = qpsk_map(bits);
    rx = awgn_channel(symbols, SNR_DB(k), 2);
    rx_bits = qpsk_demap(rx);
    ber_meas(k) = sum(bits ~= rx_bits) / N_BITS;
end

semilogy(SNR_DB, ber_th, 'k--', 'DisplayName', 'Theory');
hold on;
semilogy(SNR_DB, ber_meas, 'o-', 'DisplayName', 'Simulated');
xlabel('Eb/N0 (dB)'); ylabel('BER');
title('QPSK BER vs Eb/N0');
legend; grid on;
saveas(gcf, '../../reports/ber_curves/qpsk_awgn.png');
