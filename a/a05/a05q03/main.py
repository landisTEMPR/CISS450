# ===========================
# File : main.py
# Author : Brysen Landis
# ===========================

# N-QUEENS (backtrack)
# rows[c] = row of the queen in column c. The k-th recursive call tries every
# valid row for column k (columns 0..k-1 are already fixed). No fringe.

def valid(rows, r):
    c = len(rows)                           # column we're placing in
    for c0, r0 in enumerate(rows):
        if r0 == r: return False            # same row
        if abs(r0 - r) == c - c0: return False  # same diagonal
    return True

def backtrack(n, rows):
    if len(rows) == n: return rows
    for r in range(n):
        if valid(rows, r):
            ret = backtrack(n, rows + [r])
            if ret != None: return ret
    return None

def tostring(n, rows):
    line = '+' + '-+' * n
    s = [line]
    for r in range(n):
        s.append('|' + ''.join(['Q|' if rows[c] == r else ' |' for c in range(n)]))
        s.append(line)
    return '\n'.join(s)

if __name__ == '__main__':
    n = int(input())
    rows = backtrack(n, [])
    if rows == None:
        print("no solution")
    else:
        print(tostring(n, rows))
