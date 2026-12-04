# oled-spectrum-graph

**A MicroPython graphing driver that turns a recorded signal into a visual spectrum on a 128×64 SSD1306 OLED display.**

[![tests](https://github.com/PixelFrequency/oled-spectrum-graph/actions/workflows/tests.yml/badge.svg)](https://github.com/PixelFrequency/oled-spectrum-graph/actions/workflows/tests.yml)
![MicroPython](https://img.shields.io/badge/MicroPython-compatible-2b2728)
![License](https://img.shields.io/badge/license-MIT-green)

| Spectrum (`SPC`) | Waveform (`WAV`) | Combined (`S+W`) |
|:---:|:---:|:---:|
| ![Spectrum view](docs/img/view_spectrum.png) | ![Waveform view](docs/img/view_wave.png) | ![Combined view](docs/img/view_combined.png) |

<sub>Images produced by the PC simulator using a 500 Hz + 1500 Hz signal. The font on a real OLED looks different.</sub>

## Contents
- [What is a spectrum?](#what-is-a-spectrum)
- [Features](#features)
- [Reading the screen](#reading-the-screen)
- [Requirements](#requirements)
- [Installation](#installation)
- [Quick start](#quick-start)
- [How it works](#how-it-works)
- [Project structure](#project-structure)
- [Limitations](#limitations)
- [Contributing](#contributing)
- [License](#license)

## What is a spectrum?
A signal such as a voice or a tone can be looked at in two ways:

- **Waveform:** how the signal changes over **time**.
- **Spectrum:** which **frequencies** the signal contains, and how strong each one is.

Think of a musical chord. The waveform shows one complicated wiggly line, while the spectrum separates it into its individual notes. Each vertical bar stands for a small frequency range: **its position tells you the pitch, and its height tells you the strength.**

In the screenshots above, the signal is a mix of two tones. The spectrum shows them as two separate peaks: a tall one at 500 Hz and a shorter one at 1500 Hz.

## Features
- Automatically picks the loudest part of the recording.
- Cleans the signal before analyzing it, for sharper peaks.
- Reports the **dominant frequency** in Hz.
- Three screen views: spectrum, waveform, and both together.
- Prints a text version of the spectrum on the serial console.

> `graph.py` handles **analysis and drawing**. Communication with the display is handled by the `ssd1306` driver.

## Reading the screen
| Element | Meaning |
|---|---|
| Vertical bars | Strength of each frequency range; low frequencies on the left, high on the right |
| Tick marks under the baseline | One quarter, one half and three quarters of the displayed range |
| Bottom left | Your label (up to 4 characters) |
| Bottom center | Dominant frequency |
| Bottom right | Current view: `SPC`, `WAV` or `S+W` |

At a sampling rate of 8000 Hz, the screen covers 0 to about 4000 Hz and the tick marks sit at 1000, 2000 and 3000 Hz.

Bar heights are **relative**: they are scaled to the strongest component, so they are not calibrated units such as decibels.

## Requirements
- A MicroPython board (the example uses ESP32 pins).
- A 128×64 SSD1306 OLED.
- The [`ssd1306`](https://github.com/micropython/micropython-lib/tree/master/micropython/drivers/display/ssd1306) driver.
- A function that converts samples into frequency components. One is included in [`examples/transform.py`](examples/transform.py).

### Example wiring (I2C, ESP32)
| OLED | ESP32 |
|---|---|
| VCC | 3V3 |
| GND | GND |
| SCL | GPIO 22 |
| SDA | GPIO 21 |

## Installation
Using [`mpremote`](https://docs.micropython.org/en/latest/reference/mpremote.html):

```bash
git clone https://github.com/PixelFrequency/oled-spectrum-graph.git
cd oled-spectrum-graph
mpremote mip install ssd1306
mpremote cp graph.py examples/transform.py :
mpremote run examples/demo.py
```

## Quick start
```python
from graph import read_graph, write_graph
from transform import transform

# oled : an initialized SSD1306 object
# rec  : array or bytearray holding at least 5 seconds of samples
# fs   : sampling rate in Hz
data = read_graph(rec, fs, transform)      # analyze
write_graph(oled, data, "MIC", 0)          # draw: 0 spectrum, 1 waveform, 2 both
```

See the full [API reference](docs/API.md).

### Try it without hardware
```bash
pip install pillow
python examples/pc_simulator.py            # writes the images to docs/img
python -m unittest discover -s tests -v
```

## How it works
```mermaid
flowchart LR
    A[Recording] --> B[Pick the<br>loudest block]
    B --> C[Clean the<br>signal]
    C --> D[Split into<br>frequencies]
    D --> E[Find the<br>dominant one]
    E --> F[Draw on<br>the OLED]
```

A step-by-step explanation is in [docs/HOW_IT_WORKS.md](docs/HOW_IT_WORKS.md).

## Project structure
```text
oled-spectrum-graph/
├── graph.py              # main library
├── examples/
│   ├── demo.py           # on-board demo
│   ├── transform.py      # samples to frequency components
│   └── pc_simulator.py   # preview on a computer
├── tests/test_graph.py
├── docs/                 # API, explanation and images
├── .github/              # templates and automated tests
├── CHANGELOG.md
├── CONTRIBUTING.md
└── LICENSE
```

## Limitations
- Only the first 5 seconds are scanned, and the recording must be at least that long.
- A single block of 256 samples is analyzed; this is not a live scrolling spectrum.
- The two lowest bins are ignored when searching for the dominant frequency.
- The layout is designed for 128×64 screens.

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md). Report bugs and suggest features through *Issues*.

## License
Released under the MIT License. See [LICENSE](LICENSE).
