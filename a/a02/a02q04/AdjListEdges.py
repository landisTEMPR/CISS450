# ===========================
# File : AdjListEdges.py
# Author : Brysen Landis
# ===========================
import collections

import Edges


class AdjListEdges(Edges.Edges):
    '''
    Edges stored as an array of linked lists (collections.deque):
    self.adj[a] holds the indices of the nodes adjacent to node index a.
    '''
    def __init__(self, V, E):
        Edges.Edges.__init__(self)
        self.nodes = sorted(V)
        self.index = {v: k for k, v in enumerate(self.nodes)}
        self.adj = [collections.deque() for _ in self.nodes]
        for u, v in E:
            a, b = self.index[u], self.index[v]
            if b not in self.adj[a]:
                self.adj[a].append(b)
                if a != b:
                    self.adj[b].append(a)

    def __contains__(self, e):  # Pass in a seq (u, v) for e
        u, v = e
        if u not in self.index or v not in self.index:
            return False
        return self.index[v] in self.adj[self.index[u]]

    def __iter__(self):
        # each undirected edge once, as (i, j) with i before j
        for a, neighbors in enumerate(self.adj):
            for b in sorted(neighbors):
                if a <= b:
                    yield (self.nodes[a], self.nodes[b])

    def __str__(self):
        return '{%s}' % (', '.join(['{%s, %s}' % e for e in self]))


if __name__ == '__main__':
    E = AdjListEdges([0, 1, 2, 3], [(0, 1), (0, 3), (2, 1), (3, 1)])
    print(E)
    for k, d in enumerate(E.adj):
        print(k, list(d))
    for e in E:
        i, j = e
        print(i, j)
