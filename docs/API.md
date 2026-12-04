# API reference

## Constant
`N = 256`: number of samples analyzed.

## `read_graph(rec, fs, transform)`
Analyzes a recording and prints its spectrum on the console.

| Parameter | Description |
|---|---|
| `rec` | `array` or `bytearray` with at least `5 * fs` samples |
| `fs` | sampling rate in Hz (integer) |
| `transform` | function that takes 256 real values and returns their complex frequency components |

Returns `(wave, mag, peak, scale)`: 256 samples, 128 magnitudes, dominant frequency in Hz, and vertical scale (at least 300).

## `write_graph(oled, data, name, view)`
Clears the screen, draws one view and refreshes the display.

| Parameter | Description |
|---|---|
| `oled` | object providing `fill`, `text`, `show` and `framebuf` |
| `data` | result of `read_graph` |
| `name` | label of up to 4 characters |
| `view` | `0` spectrum, `1` waveform, `2` both |

## `bars(oled, mag, scale, height)`
Draws the spectrum bars on the baseline `y = 52`. Does not call `show()`.

## `waveform(oled, wave, center, height)`
Draws the waveform (every second sample) centered at `y = center`. Does not call `show()`.

## `peak_to_peak(rec, i)`
Returns the peak-to-peak value of the block starting at index `i`.

