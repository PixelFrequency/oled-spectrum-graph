# How it works

## 1. Pick the loudest block
The recording is divided into blocks of 256 samples. For each one, the difference between its highest and lowest value (peak-to-peak) is measured, and the largest wins. This skips silent parts.

## 2. Remove the offset
Sensors usually produce a signal centered above zero. Subtracting the average removes that constant level, which would otherwise appear as a large false bar at 0 Hz.

## 3. Smooth the edges
Cutting a block out of a longer signal creates abrupt edges that smear energy into neighboring frequencies. A Hann window fades both ends smoothly:

`w[n] = 0.5 - 0.5 * cos(2 * pi * n / (N - 1))`

## 4. Split into frequencies
The transform function turns the 256 samples into frequency components. The strength (magnitude) of the first 128 forms the spectrum. The other half mirrors it for real signals.

## 5. Understand the frequency axis
Each position `k` in the spectrum, called a bin, corresponds to:

`f = k * fs / N`

| Sampling rate `fs` | Spacing between bins | Highest bin shown |
|---|---|---|
| 1024 Hz | 4 Hz | 508 Hz |
| 8000 Hz | 31.25 Hz | 3968.75 Hz |
| 16000 Hz | 62.5 Hz | 7937.5 Hz |

A higher sampling rate shows a wider range, but with less detail. The reported frequency is that of the strongest bin, so its precision is limited by the bin spacing.

## 6. Scale and draw
Bars are scaled to the strongest component. A minimum scale of 300 keeps background noise from filling the screen during silence. Each of the 128 bins takes one pixel column.

The console version groups the bins in fours, giving 32 horizontal bars.
