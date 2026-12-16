# ===========================
# File : AdjMatrixEdges.py
# Author : Brysen Landis
# ===========================
import Edges


class AdjMatrixEdges(Edges.Edges):
    '''
    Edges stored in an adjacency matrix: self.M[a][b] is 1 exactly when the
    nodes with indices a and b are joined by an edge (0 otherwise).
    '''
    def __init__(self, V, E):
        Edges.Edges.__init__(self)
        self.nodes = sorted(V)
        self.index = {v: k for k, v in enumerate(self.nodes)}
        n = len(self.nodes)
        self.M = [[0] * n for _ in range(n)]
        for u, v in E:
            a, b = self.index[u], self.index[v]
            self.M[a][b] = 1
            self.M[b][a] = 1

    def __contains__(self, e):  # Pass in a seq (u, v) for e
        u, v = e
        if u not in self.index or v not in self.index:
            return False
        return self.M[self.index[u]][self.index[v]] == 1

    def __iter__(self):
        # each undirected edge once, as (i, j) with i before j
        n = len(self.nodes)
        for a in range(n):
            for b in range(a, n):
                if self.M[a][b] == 1:
                    yield (self.nodes[a], self.nodes[b])

    def __str__(self):
        return '{%s}' % (', '.join(['{%s, %s}' % e for e in self]))


if __name__ == '__main__':
    E = AdjMatrixEdges([0, 1, 2, 3], [(0, 1), (0, 3), (2, 1), (3, 1)])
    print(E)
    for row in E.M:
        print(row)
    for e in E:
        i, j = e
        print(i, j)
