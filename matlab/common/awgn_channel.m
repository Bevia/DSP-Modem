function rx = awgn_channel(tx, snr_db, bits_per_symbol)
% Add complex AWGN. snr_db is Eb/N0 in dB.
snr_lin = 10^(snr_db/10);
es_n0 = snr_lin * bits_per_symbol;
sig_power = mean(abs(tx).^2);
noise_var = sig_power / es_n0;
noise = sqrt(noise_var/2) * (randn(size(tx)) + 1j*randn(size(tx)));
rx = tx + noise;
end
