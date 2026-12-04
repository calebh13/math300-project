import heapq
from math import inf

def dijkstra(graph, source):
    """Return the shortest distance from source to every vertex (inf if unreachable)."""
    dist = [inf] * len(graph)
    dist[source] = 0
    heap = [(0, source)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue  # u was already reached by a shorter path
        for v, weight in graph[u]:
            if d + weight < dist[v]:
                dist[v] = d + weight
                heapq.heappush(heap, (dist[v], v))
    return dist
