# pc_simulator.py : runs graph.py on a computer and saves the screen as PNG
# Requires Pillow:  pip install pillow
import math
import os
import sys
from array import array

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..")]
from transform import transform                          # noqa: E402
from graph import read_graph, write_graph    # noqa: E402


class FrameBuf:
    def __init__(self, d):
        self.d = d

    def vline(self, x, y, h, c):
        self.d.line((x, y, x, y + h - 1), fill=c)

    def hline(self, x, y, w, c):
        self.d.line((x, y, x + w - 1, y), fill=c)

    def line(self, x1, y1, x2, y2, c):
        self.d.line((x1, y1, x2, y2), fill=c)


class FakeOled:
    """Mimics the SSD1306 methods used by graph.py (the font is approximate)."""

    def __init__(self):
        self.img = Image.new("1", (128, 64), 0)
        self.d = ImageDraw.Draw(self.img)
        self.framebuf = FrameBuf(self.d)

    def fill(self, c):
        self.d.rectangle((0, 0, 127, 63), fill=c)

    def text(self, s, x, y):
        # each character is 8 px wide, as in framebuf
        for i, ch in enumerate(s):
            glyph = Image.new("1", (16, 16), 0)
            ImageDraw.Draw(glyph).text((0, 0), ch, fill=1)
            box = glyph.getbbox()
            if box:
                w = min(box[2] - box[0], 7)      # fit wide letters in the cell
                part = glyph.crop((box[0], 2, box[2], 12)).resize((w, 10))
                self.img.paste(part, (x + 8 * i, y - 1), part)

    def show(self):
        pass


def main():
    fs = 8000
    rec = array("H", (int(2048
                           + 900 * math.sin(2 * math.pi * 500 * n / fs)
                           + 400 * math.sin(2 * math.pi * 1500 * n / fs))
                       for n in range(5 * fs)))
    data = read_graph(rec, fs, transform)
    out_dir = os.path.join(HERE, "..", "docs", "img")
    os.makedirs(out_dir, exist_ok=True)
    oled = FakeOled()
    for view, name in enumerate(("spectrum", "wave", "combined")):
        write_graph(oled, data, "SIM", view)
        big = oled.img.resize((512, 256), Image.NEAREST).convert("RGB")
        big.save(os.path.join(out_dir, "view_%s.png" % name))


if __name__ == "__main__":
    main()
