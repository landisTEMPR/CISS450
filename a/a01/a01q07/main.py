# ===========================
# File : main.py
# Author : Brysen Landis
# ===========================


def floatrange(a, b=None, c=1):
    """Like range but for floats: floatrange(b), floatrange(a, b),
    floatrange(a, b, c)."""
    if b is None:
        a, b = 0, a
    a, b, c = float(a), float(b), float(c)
    if c == 0:
        raise ValueError("floatrange: step must not be zero")
    # Compute each value as a + i*c (instead of repeatedly adding c) so
    # rounding errors do not accumulate.
    xs = []
    i = 0
    while True:
        x = a + i * c
        if (c > 0 and x >= b) or (c < 0 and x <= b):
            break
        xs.append(x)
        i += 1
    return xs


if __name__ == '__main__':
    a = float(input())
    b = input()     # enter "" (w/o quotes) for default b and c
    c = input()     # enter "" (w/o quotes) for default c
    if b == '':
        print(floatrange(a))
    else:
        b = float(b)
        if c == '':
            print(floatrange(a, b))
        else:
            c = float(c)
            print(floatrange(a, b, c))
