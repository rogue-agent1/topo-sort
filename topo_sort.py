#!/usr/bin/env python3
"""topo_sort - Topological sorting (Kahn's and DFS-based)."""
import sys
from collections import deque

class DAG:
    def __init__(self, n):
        self.n = n
        self.adj = [[] for _ in range(n)]
        self.in_degree = [0]*n

    def add_edge(self, u, v):
        self.adj[u].append(v)
        self.in_degree[v] += 1

    def kahn_sort(self):
        deg = list(self.in_degree)
        queue = deque(i for i in range(self.n) if deg[i] == 0)
        result = []
        while queue:
            u = queue.popleft()
            result.append(u)
            for v in self.adj[u]:
                deg[v] -= 1
                if deg[v] == 0:
                    queue.append(v)
        return result if len(result) == self.n else None

    def dfs_sort(self):
        visited = [0]*self.n  # 0=unvisited, 1=in-progress, 2=done
        result = []
        has_cycle = [False]
        def dfs(u):
            if has_cycle[0]: return
            visited[u] = 1
            for v in self.adj[u]:
                if visited[v] == 1:
                    has_cycle[0] = True
                    return
                if visited[v] == 0:
                    dfs(v)
            visited[u] = 2
            result.append(u)
        for i in range(self.n):
            if visited[i] == 0:
                dfs(i)
        if has_cycle[0]:
            return None
        return list(reversed(result))

    def all_topo_sorts(self):
        results = []
        deg = list(self.in_degree)
        current = []
        visited = [False]*self.n
        def bt():
            flag = False
            for i in range(self.n):
                if deg[i] == 0 and not visited[i]:
                    flag = True
                    visited[i] = True
                    current.append(i)
                    for v in self.adj[i]:
                        deg[v] -= 1
                    bt()
                    current.pop()
                    visited[i] = False
                    for v in self.adj[i]:
                        deg[v] += 1
            if not flag:
                results.append(list(current))
        bt()
        return results

def test():
    g = DAG(6)
    g.add_edge(5,2); g.add_edge(5,0); g.add_edge(4,0); g.add_edge(4,1)
    g.add_edge(2,3); g.add_edge(3,1)
    order = g.kahn_sort()
    assert order is not None
    assert len(order) == 6
    pos = {v: i for i, v in enumerate(order)}
    for u in range(6):
        for v in g.adj[u]:
            assert pos[u] < pos[v]
    order2 = g.dfs_sort()
    assert order2 is not None
    pos2 = {v: i for i, v in enumerate(order2)}
    for u in range(6):
        for v in g.adj[u]:
            assert pos2[u] < pos2[v]
    cycle = DAG(3)
    cycle.add_edge(0,1); cycle.add_edge(1,2); cycle.add_edge(2,0)
    assert cycle.kahn_sort() is None
    assert cycle.dfs_sort() is None
    small = DAG(3)
    small.add_edge(0,1); small.add_edge(0,2)
    all_sorts = small.all_topo_sorts()
    assert len(all_sorts) == 2
    print("All tests passed!")

if __name__ == "__main__":
    test() if "--test" in sys.argv else print("topo_sort: Topological sorting. Use --test")
