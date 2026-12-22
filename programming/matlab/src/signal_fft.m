% SIGNAL_FFT Plot a single-sided magnitude spectrum for a sampled sine.
fs = 100;
N = 100;
t = (0:N-1) / fs;
x = sin(2*pi*10*t);
X = fft(x);
P2 = abs(X / N);
P1 = P2(1:N/2+1);
P1(2:end-1) = 2 * P1(2:end-1);
f = fs * (0:N/2) / N;
plot(f, P1);
xlabel('Frequency (Hz)');
ylabel('Magnitude');
title('Single-sided FFT magnitude');
grid on;
