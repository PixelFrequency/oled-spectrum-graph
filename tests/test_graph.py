import math
import os
import sys
import unittest
from array import array

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path[:0] = [RAIZ, os.path.join(RAIZ, "examples")]
from transform import transform                                  # noqa: E402
from graph import N, peak_to_peak, read_graph            # noqa: E402

FS = 8000


def tone(f):
    return array("H", (int(2048 + 1000 * math.sin(2 * math.pi * f * n / FS))
                       for n in range(5 * FS)))


class GraphTests(unittest.TestCase):
    def test_block_range(self):
        self.assertEqual(peak_to_peak(array("H", [5, 9, 1] + [4] * N), 0), 8)

    def test_dominant_frequency(self):
        for f in (250, 500, 1000, 3000):
            wave, mag, peak, scale = read_graph(tone(f), FS, transform)
            self.assertEqual(peak, f)
            self.assertEqual((len(wave), len(mag)), (N, N // 2))

    def test_minimum_scale_on_silence(self):
        rec = array("H", [2048] * (5 * FS))
        self.assertEqual(read_graph(rec, FS, transform)[3], 300)


if __name__ == "__main__":
    unittest.main()
