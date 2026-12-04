# transform.py : converts samples into frequency components (pure Python)
# The input length must be a power of 2.
import math


def transform(x):
    n = len(x)
    if n == 1:
        return [complex(x[0])]
    even, odd = transform(x[0::2]), transform(x[1::2])
    out = [0j] * n
    for k in range(n // 2):
        a = -2 * math.pi * k / n
        t = complex(math.cos(a), math.sin(a)) * odd[k]
        out[k] = even[k] + t
        out[k + n // 2] = even[k] - t
    return out
