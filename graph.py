# graph.py : spectrum ANALYSIS and DRAWING library
import math

N = 256                                                   # number of samples analyzed

def peak_to_peak(rec, i):                                 # peak-to-peak of the block starting at i
    block = memoryview(rec)[i:i + N]
    return max(block) - min(block)

# ===== READ: analyze the recording =====
def read_graph(rec, fs, transform):
    i = max(range(0, 5 * fs - N + 1, N), key=lambda i: peak_to_peak(rec, i))
    wave = list(rec[i:i + N])                             # loudest block
    avg = sum(wave) / N
    x = [(wave[n] - avg) * (0.5 - 0.5 * math.cos(2 * math.pi * n / (N - 1)))
         for n in range(N)]                               # remove offset, apply Hann window
    mag = [abs(c) for c in transform(x)[:128]]
    k = mag.index(max(mag[2:]), 2)                        # strongest frequency
    peak, scale = k * fs / N, max(mag[k], 300)
    for k in range(0, 128, 4):                            # spectrum on the console
        bar = "#" * min(40, int(max(mag[k:k + 4]) / scale * 40))
        print("%5d Hz |%s" % (int(k * fs / N), bar))
    return wave, mag, peak, scale

# ===== DRAW =====
def bars(oled, mag, scale, height):                       # spectrum
    for k in range(128):
        h = int(mag[k] / scale * height)
        if h > 0:
            oled.framebuf.vline(k, 52 - h, h, 1)
    oled.framebuf.hline(0, 52, 128, 1)
    for k in (32, 64, 96):
        oled.framebuf.vline(k, 53, 3, 1)

def waveform(oled, wave, center, height):                 # signal over time
    avg = sum(wave) / N
    amp = max(20, max([abs(v - avg) for v in wave]))
    y = [int(center - (v - avg) / amp * height) for v in wave[::2]]
    for i in range(1, 128):
        oled.framebuf.line(i - 1, y[i - 1], i, y[i], 1)

def write_graph(oled, data, name, view):
    wave, mag, peak, scale = data
    oled.fill(0)
    if view == 0:
        bars(oled, mag, scale, 50)
    elif view == 1:
        waveform(oled, wave, 28, 24)
    else:
        waveform(oled, wave, 11, 10)
        bars(oled, mag, scale, 26)
    oled.text(name, 0, 56)
    oled.text(str(int(peak)) + " Hz", 36, 56)
    oled.text(("SPC", "WAV", "S+W")[view], 104, 56)
    oled.show()
