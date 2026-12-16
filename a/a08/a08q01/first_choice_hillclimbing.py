import random
from opt2 import opt2_successor

def first_choice_hillclimbing(obj, points,
                              successor_method='p2',
                              maxtries=None):
    """
    Termination condition: max number of tries if len(points) by default
    """
    N = len(points)
    if N == 1: return False
    if maxtries == None:
        maxtries = N

    h = obj(points)
    for k in range(maxtries):
        while 1:
            i = random.randrange(N)
            j = random.randrange(N)
            if i != j: break

        if successor_method == 'p2':
            tpoints = points[:]
            tpoints[i], tpoints[j] = tpoints[j], tpoints[i]
        elif successor_method == 'o2':
            tpoints = opt2_successor(points, i, j)
            if tpoints == None: continue

        if obj(tpoints) < h: return tpoints     # strictly better
    return False
