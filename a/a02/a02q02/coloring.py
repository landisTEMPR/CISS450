# ===========================
# File : coloring.py
# Author : Brysen Landis
# ===========================


def is_coloring(G, c):
    """True iff c colors every node of G and adjacent nodes get different
    colors. c is a dictionary node -> color (a list of (node, color) pairs is
    also accepted, which is what main.py builds)."""
    if not isinstance(c, dict):
        c = dict(c)
    for v in G.V:
        if v not in c:
            return False
    for e in G.E:
        i, j = e
        if c[i] == c[j]:
            return False
    return True
