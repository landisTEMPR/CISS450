import random
from opt2 import opt2_successor

def stochastic_hillclimbing(obj, points, successor_method='p2'):
    """
    Pick a random strictly better successor. A successor that shortens the
    path more has a higher chance of being picked: its chance is proportional
    to old_h - new_h (we are minimizing).
    """
    old_h = obj(points)
    N = len(points)

    # objective value -> list of successors with that value
    groups = {}
    for i in range(N):
        for j in range(i + 1, N):
            if successor_method == 'p2':
                new_points = points[:]
                new_points[i], new_points[j] = new_points[j], new_points[i]
            elif successor_method == 'o2':
                new_points = opt2_successor(points, i, j)
                if new_points == None: continue
            new_h = obj(new_points)
            if new_h < old_h:
                groups.setdefault(new_h, []).append(new_points)

    if len(groups) == 0: return False

    # intervals: smallest improvement first, width = improvement
    hs = sorted(groups.keys(), reverse=True)
    total = sum([old_h - h for h in hs])
    x = random.random()                         # [0.0, 1.0)
    if x == 0.0: x = 1.0                        # (0.0, 1.0] so the input state is never picked
    x = x * total
    upper = 0.0
    for h in hs:
        upper += old_h - h
        if x <= upper:
            return random.choice(sorted(groups[h]))
    return random.choice(sorted(groups[hs[-1]]))  # rounding: x is right at the top
