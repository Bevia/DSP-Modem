% RRC filter design and eye diagram demo
clear; clc; close all;
addpath('../common');

SPS = 4; ROLLOFF = 0.35; SPAN = 8;
h = rrc_filter(SPS, ROLLOFF, SPAN);

N = 1000;
bits = randi([0 1], 1, N*2);
syms = qpsk_map(bits);
tx_up = upsample(syms, SPS);
tx_filt = filter(h, 1, tx_up);

% Eye diagram
eyediagram(real(tx_filt), 2*SPS);
title('Eye Diagram — RRC filtered QPSK');
