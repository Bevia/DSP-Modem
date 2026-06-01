function symbols = qpsk_map(bits)
% Gray-coded QPSK mapper. bits must be even-length row vector.
pairs = reshape(bits, 2, [])';
idx = pairs(:,1)*2 + pairs(:,2);  % 0-based index
lut = [1+1j; -1+1j; 1-1j; -1-1j] / sqrt(2);
symbols = lut(idx+1).';
end
