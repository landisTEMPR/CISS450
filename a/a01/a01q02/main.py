# ===========================
# File : main.py
# Author : Brysen Landis
# ===========================


def move(direction=None, m=None):
    i = m.index(' ')
    if direction == 'left':
        if i > 0:
            m[i - 1], m[i] = m[i], m[i - 1]
    elif direction == 'right':
        if i < len(m) - 1:
            m[i + 1], m[i] = m[i], m[i + 1]
    else:
        raise ValueError("ERROR in move: invalid direction %s" % direction)
    return m


if __name__ == '__main__':
    direction = input()     # for instance enter "right" (without quotes)
    s = input()             # for instance enter "0342 8" (without quotes)
    m = list(s)
    print(move(direction=direction, m=m))
