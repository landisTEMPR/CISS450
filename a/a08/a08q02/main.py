# ===========================
# File : main.py
# Author : Brysen Landis
# ===========================

# N-QUEENS: backtrack vs local search
# =======================================
# state: rows[c] = row of the queen in column c (one queen per column)
# h(s):  # of attacking pairs (same row or same diagonal). Goal: h = 0.
#
# bt: recursive backtrack, column by column (no fringe)
# ls: hill climbing with random restart
#     action: move ONE queen to another row in its column
#     pick the successor with the smallest h (ties: random.choice(sorted(...)))
#     if no successor is better, restart with a random state
#     every successor computed or restart counts as one iteration
# ========================================

import random
import time

def tostring(n, rows):
    line = '+' + '-+' * n
    s = [line]
    for r in range(n):
        s.append('|' + ''.join(['Q|' if rows[c] == r else ' |' for c in range(n)]))
        s.append(line)
    return '\n'.join(s)

def h(rows):
    n = len(rows)
    ret = 0
    for c0 in range(n):
        for c1 in range(c0 + 1, n):
            if rows[c0] == rows[c1]: ret += 1                       # same row
            elif abs(rows[c0] - rows[c1]) == c1 - c0: ret += 1      # same diagonal
    return ret

#==============================================================================
# Backtrack
#==============================================================================
def valid(rows, r):
    c = len(rows)
    for c0, r0 in enumerate(rows):
        if r0 == r: return False
        if abs(r0 - r) == c - c0: return False
    return True

def backtrack(n, rows=None):
    if rows == None: rows = []
    if len(rows) == n: return rows
    for r in range(n):
        if valid(rows, r):
            ret = backtrack(n, rows + [r])
            if ret != None: return ret
    return None

#==============================================================================
# Local search (hill climbing with random restart)
#==============================================================================
def random_state(n):
    return [random.randrange(n) for _ in range(n)]

def hillclimbing(rows):
    n = len(rows)
    best_h = h(rows)
    good = []
    for c in range(n):
        for r in range(n):
            if r == rows[c]: continue
            new_rows = rows[:]
            new_rows[c] = r
            new_h = h(new_rows)
            if new_h < best_h:
                best_h = new_h
                good = [new_rows]
            elif new_h == best_h and len(good) != 0:
                good.append(new_rows)
    if len(good) == 0: return False             # stuck
    return random.choice(sorted(good))

def localsearch(n, M):
    rows = random_state(n)
    best = rows
    iteration = 0
    while h(rows) != 0 and iteration < M:
        iteration += 1
        new_rows = hillclimbing(rows)
        if new_rows == False:
            rows = random_state(n)              # restart
        else:
            rows = new_rows
        if h(rows) < h(best): best = rows
    return best, iteration

#==============================================================================
# main
#==============================================================================
if __name__ == '__main__':
    seed = int(input("seed: "))
    random.seed(seed)
    n = int(input("n: "))
    method = input("bt-backtrack or ls-local search: ")

    start = time.process_time()
    if method == 'bt':
        rows = backtrack(n)
    else:
        M = int(input("number of iterations: "))
        rows, iterations = localsearch(n, M)
    end = time.process_time()

    if rows == None:
        print("no solution")
    else:
        print(tostring(n, rows))
        print("h: %s" % h(rows))
        if method != 'bt': print("iterations: %s" % iterations)
    print("time: %s" % (end - start))
