"""
Utility function for opt-2 successor
"""

def orientation(p, q, r):
    # > 0 if p, q, r turn left, < 0 if they turn right, 0 if on one line
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])

def intersect(a, b, c, d):
    # True iff segment a-b and segment c-d cross at exactly one point that is
    # inside both segments (touching at an endpoint or overlapping is not)
    o1 = orientation(a, b, c)
    o2 = orientation(a, b, d)
    o3 = orientation(c, d, a)
    o4 = orientation(c, d, b)
    return o1 * o2 < 0 and o3 * o4 < 0

def opt2_successor(points, i, j):
    """
    Returns a list of points if points[i]-points[i+1] intersects with
    points[j]-points[j+1] at a unique point. Otherwise, None is returned.

    Note that the new set of points can have a larger length, i.e.,
    this function does not check for lengths.

    Note that if i is j, None is returned.
    """
    N = len(points)
    i = i % N
    j = j % N
    if i == j: return None
    if i > j: i, j = j, i

    a, b = points[i], points[(i + 1) % N]
    c, d = points[j], points[(j + 1) % N]
    if not intersect(a, b, c, d): return None

    # swap points i+1 and j and reverse the path between them
    return points[:i + 1] + points[i + 1:j + 1][::-1] + points[j + 1:]


if __name__ == '__main__':
    # example from the assignment: indices 2 and 6 cross
    points = [(0, 0), (2, 0), (4, 2), (6, 0), (8, 0), (8, 2), (6, 2), (4, 0), (2, 2), (0, 2)]
    print(opt2_successor(points, 2, 6))
    print("Expected: [(0, 0), (2, 0), (4, 2), (6, 2), (8, 2), (8, 0), (6, 0), (4, 0), (2, 2), (0, 2)]")
    print(opt2_successor(points, 0, 4))     # no crossing
    print(opt2_successor(points, 3, 3))     # i is j
