# ===========================
# File : main.py
# Author : Brysen Landis
# ===========================
import AdjListGraph
from coloring import is_coloring


if __name__ == '__main__':
    n = int(input("number of nodes: "))
    V = list(range(n))
    E = []
    while 1:
        i = int(input())
        if i == -1:     # stop entering edges if input is -1
            break
        j = int(input())
        E.append((i, j))
    G = AdjListGraph.AdjListGraph(V, E)
    c = []
    for i in V:
        color = input('color for %s: ' % i)
        c.append((i, color))
    print(is_coloring(G, c))
