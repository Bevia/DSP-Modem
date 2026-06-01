function h = rrc_filter(sps, rolloff, span)
% Root-raised cosine FIR filter design.
n_taps = span*sps + 1;
t = (-(n_taps-1)/2 : (n_taps-1)/2) / sps;
h = zeros(1, n_taps);
for i = 1:n_taps
    ti = t(i);
    if ti == 0
        h(i) = 1 - rolloff + 4*rolloff/pi;
    elseif abs(ti) == 1/(4*rolloff)
        h(i) = rolloff/sqrt(2) * ((1+2/pi)*sin(pi/(4*rolloff)) + (1-2/pi)*cos(pi/(4*rolloff)));
    else
        num = sin(pi*ti*(1-rolloff)) + 4*rolloff*ti*cos(pi*ti*(1+rolloff));
        den = pi*ti*(1 - (4*rolloff*ti)^2);
        h(i) = num/den;
    end
end
h = h / sqrt(sum(h.^2));
end
