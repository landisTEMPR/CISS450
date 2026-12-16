import random
from math import e as e
from opt2 import opt2_successor

def simulated_annealing(obj, points, successor_method='p2',
                        t=0,
                        T0=10.0**50,
                        r=0.95
                        ):

    """
    The time schedule is T = T0 * (r ** t)
    """

    T = T0 * r**t

    if T == 0: # our case, this will not happen
        return points

    # random successor
    N = len(points)
    if N == 1: return points
    if successor_method == 'p2':
        while 1:
            i = random.randrange(N)
            j = random.randrange(N)
            if i != j: break
        new_points = points[:]
        new_points[i], new_points[j] = new_points[j], new_points[i]
    elif successor_method == 'o2':
        new_points = None
        for k in range(N):                      # try N random pairs for a crossing
            while 1:
                i = random.randrange(N)
                j = random.randrange(N)
                if i != j: break
            new_points = opt2_successor(points, i, j)
            if new_points != None: break
        if new_points == None: return points    # no crossing found: no change

    D = obj(new_points) - obj(points)
    if D < 0: return new_points                 # better: always take it
    x = random.random()
    if x < e ** (-D / T): return new_points     # worse: take it with probability e^(-D/T)
    return points
