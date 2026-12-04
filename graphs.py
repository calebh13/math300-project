"""
A graph with n vertices is a dict where graph[u] is the list of edges (v, weight)
out of vertex u, for every vertex u in 0, 1, ..., n - 1.
"""
import random

Graph = dict[int, list[tuple[int, int]]]

def random_graph(n: int, m: int) -> Graph:
    """Return a random graph with n vertices and m directed edges.
    Weights need to be positive (see duan.py).
    """
    graph = {u: [] for u in range(n)}
    for _ in range(m):
        u = random.randrange(n)
        v = random.randrange(n)
        graph[u].append((v, random.randint(1, 100)))
    return graph
