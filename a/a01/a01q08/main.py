# ===========================
# File : main.py
# Author : Brysen Landis
# ===========================


def matrix(n, s, separator=','):
    values = s.split(separator)
    return [values[i:i + n] for i in range(0, len(values), n)]


def f(nodes):
    """Path as a list of nodes -> list of edges."""
    return [[nodes[i], nodes[i + 1]] for i in range(len(nodes) - 1)]


def g(edges):
    """List of edges of a path -> path as a list of nodes."""
    if not edges:
        return []
    return [edges[0][0]] + [edge[1] for edge in edges]


if __name__ == '__main__':
    option = int(input())
    if option == 1:         # test f
        s = input()         # enter "a,b,c,d,e" (without double-quotes)
        xs = s.split(",")   # xs is ["a", "b", "c", "d", "e"]
        print(f(xs))
    else:                   # test g
        s = input()         # enter "a,b,b,c,c,d,d,e" (without double-quotes)
        xs = matrix(2, s)   # xs is [["a","b"],["b","c"],["c", "d"],["d", "e"]]
        print(g(xs))
