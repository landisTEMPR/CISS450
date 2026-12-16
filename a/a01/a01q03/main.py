# ===========================
# File : main.py
# Author : Brysen Landis
# ===========================


def matrix(n, s, separator=','):
    values = s.split(separator)
    return [values[i:i + n] for i in range(0, len(values), n)]


# (row change, column change) for each direction
DELTA = {'N': (-1, 0), 'S': (1, 0), 'E': (0, 1), 'W': (0, -1)}


def move2(direction, m, target=' '):
    if direction not in DELTA:
        raise ValueError("ERROR in move2: invalid direction %s" % direction)
    for r, row in enumerate(m):
        if target in row:
            c = row.index(target)
            break
    else:
        return m
    dr, dc = DELTA[direction]
    r2, c2 = r + dr, c + dc
    if 0 <= r2 < len(m) and 0 <= c2 < len(m[r2]):
        m[r][c], m[r2][c2] = m[r2][c2], m[r][c]
    return m


if __name__ == '__main__':
    direction = input()         # for instance enter "N" (w/o quotes)
    s = input()                 # for instance enter "1,2,3,4,5,6,7, ,8" (w/o quotes)
    n = int(input())            # for instance enter 3
    m = matrix(n, s)
    target = input()            # for instance enter " " (w/o quotes)
                                # Enter "" (w/o quotes) for default case.
    if target == '':
        print(move2(direction=direction, m=m))
    else:
        print(move2(direction=direction, m=m, target=target))
