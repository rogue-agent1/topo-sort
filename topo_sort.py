#!/usr/bin/env python3
"""topo_sort: Topological sort (Kahn's + DFS)."""
from collections import deque
import sys

def kahn_sort(adj, n):
    indegree = [0] * n
    for u in range(n):
        for v in adj.get(u, []):
            indegree[v] += 1
    queue = deque(u for u in range(n) if indegree[u] == 0)
    result = []
    while queue:
        u = queue.popleft()
        result.append(u)
        for v in adj.get(u, []):
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)
    if len(result) != n:
        raise ValueError("Cycle detected")
    return result

def dfs_sort(adj, n):
    WHITE, GRAY, BLACK = 0, 1, 2
    color = [WHITE] * n
    result = []
    def visit(u):
        if color[u] == GRAY: raise ValueError("Cycle detected")
        if color[u] == BLACK: return
        color[u] = GRAY
        for v in adj.get(u, []):
            visit(v)
        color[u] = BLACK
        result.append(u)
    for u in range(n):
        if color[u] == WHITE:
            visit(u)
    result.reverse()
    return result

def test():
    # DAG: 0->1, 0->2, 1->3, 2->3
    adj = {0: [1, 2], 1: [3], 2: [3]}
    r1 = kahn_sort(adj, 4)
    r2 = dfs_sort(adj, 4)
    for r in [r1, r2]:
        assert r.index(0) < r.index(1)
        assert r.index(0) < r.index(2)
        assert r.index(1) < r.index(3)
        assert r.index(2) < r.index(3)
    # Cycle detection
    adj_cycle = {0: [1], 1: [2], 2: [0]}
    for fn in [lambda: kahn_sort(adj_cycle, 3), lambda: dfs_sort(adj_cycle, 3)]:
        try: fn(); assert False
        except ValueError: pass
    # Linear chain
    adj2 = {0: [1], 1: [2], 2: [3]}
    assert kahn_sort(adj2, 4) == [0, 1, 2, 3]
    # Disconnected
    adj3 = {0: [1], 2: [3]}
    r = kahn_sort(adj3, 4)
    assert r.index(0) < r.index(1)
    assert r.index(2) < r.index(3)
    print("All tests passed!")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "test": test()
    else: print("Usage: topo_sort.py test")
