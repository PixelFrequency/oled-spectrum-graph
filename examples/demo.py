# demo.py : runs graph.py on the board with a synthetic signal (no microphone)
# Required on the board: graph.py, transform.py and the ssd1306 driver.
import math
import time
from array import array
from machine import Pin, I2C
import ssd1306
from transform import transform
from graph import read_graph, write_graph

# Example ESP32 pins; change them to match your board
i2c = I2C(0, scl=Pin(22), sda=Pin(21))
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

FS = 1024      # low sampling rate to save RAM
TONE = 125     # Hz

# read_graph scans the first 5 seconds of the recording
rec = array("H", (int(2048 + 1000 * math.sin(2 * math.pi * TONE * n / FS))
                   for n in range(5 * FS)))
data = read_graph(rec, FS, transform)

while True:
    for view in range(3):
        write_graph(oled, data, "DEMO", view)
        time.sleep(2)
