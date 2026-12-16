# ===========================
# File : AdjMatrixGraph.py
# Author : Brysen Landis
# ===========================
import Graph
import VertexSet
import AdjMatrixEdges


class AdjMatrixGraph(Graph.Graph):
    '''
    If G is a graph object, then
    G.E -- edges stored as an adjacency matrix; iterating over G.E gives
           each edge as a pair (i, j)
    '''
    def __init__(self, V, E):
        Graph.Graph.__init__(self)
        self.__V = VertexSet.VertexSet(V)
        self.__E = AdjMatrixEdges.AdjMatrixEdges(V, E)

    def get_V(self):
        return self.__V
    V = property(get_V, None)

    def get_E(self):
        return self.__E
    E = property(get_E, None)

    def is_node(self, i):
        return i in self.__V

    def is_edge(self, i, j):
        return (i, j) in self.__E

    def is_adj(self, i, j):
        return self.is_edge(i, j)

    def __str__(self):
        return '<AdjMatrixGraph V=%s, E=%s>' % (str(self.__V), str(self.__E))


if __name__ == '__main__':
    G = AdjMatrixGraph([0, 1, 2, 3], [(0, 1), (0, 3), (2, 1), (3, 1)])
    print("G:", G)
    for e in G.E:
        i, j = e
        print(i, j)
