# ===========================
# File : main.py
# Author : Brysen Landis
# ===========================


def matrix(n, s, separator=','):
    values = s.split(separator)
    return [values[i:i + n] for i in range(0, len(values), n)]


def attacking_pairs(m):
    """Number of pairs of queens on the same row, column or diagonal
    (pieces in between are ignored)."""
    queens = [(r, c) for r, row in enumerate(m) for c, x in enumerate(row) if x == 'Q']
    count = 0
    for i in range(len(queens)):
        for j in range(i + 1, len(queens)):
            (r1, c1), (r2, c2) = queens[i], queens[j]
            if r1 == r2 or c1 == c2 or abs(r1 - r2) == abs(c1 - c2):
                count += 1
    return count


if __name__ == '__main__':
    # For this:
    # +-+-+-+
    # |Q|Q| |
    # +-+-+-+
    # | | |Q|
    # +-+-+-+
    # | | | |
    # +-+-+-+
    s = input()         # enter "Q,Q, , , ,Q, , , " (without double-quotes)
    n = int(input())    # enter 3
    m = matrix(n, s)    # m is a 3-by-3 2D array
    print(attacking_pairs(m))
