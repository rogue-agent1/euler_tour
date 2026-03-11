#!/usr/bin/env python3
"""Euler tour/circuit in graphs — Hierholzer's algorithm. Zero deps."""

def euler_circuit(n, edges):
    from collections import defaultdict
    adj = defaultdict(list)
    for u, v in edges:
        adj[u].append(v); adj[v].append(u)
    # Check all vertices have even degree
    for v in adj:
        if len(adj[v]) % 2 != 0: return None
    stack = [edges[0][0] if edges else 0]
    circuit = []
    local_adj = {v: list(neighbors) for v, neighbors in adj.items()}
    while stack:
        v = stack[-1]
        if local_adj.get(v):
            u = local_adj[v].pop()
            if v in local_adj.get(u, []):
                local_adj[u].remove(v)
                stack.append(u)
        else:
            circuit.append(stack.pop())
    return circuit[::-1]

def euler_path(n, edges):
    from collections import defaultdict
    adj = defaultdict(list)
    for u, v in edges:
        adj[u].append(v); adj[v].append(u)
    odd = [v for v in adj if len(adj[v]) % 2 != 0]
    if len(odd) not in (0, 2): return None
    start = odd[0] if odd else (edges[0][0] if edges else 0)
    stack = [start]; path = []
    local_adj = {v: list(nb) for v, nb in adj.items()}
    while stack:
        v = stack[-1]
        if local_adj.get(v):
            u = local_adj[v].pop()
            if v in local_adj.get(u, []):
                local_adj[u].remove(v)
                stack.append(u)
        else:
            path.append(stack.pop())
    return path[::-1]

def test():
    # Square with diagonals: all even degree
    edges = [(0,1),(1,2),(2,3),(3,0),(0,2),(1,3)]
    circuit = euler_circuit(4, edges)
    assert circuit and circuit[0] == circuit[-1]
    assert len(circuit) == len(edges) + 1
    # Path: Königsberg-like
    edges2 = [(0,1),(0,1),(0,2),(1,2)]
    path = euler_path(3, edges2)
    assert path is not None
    print(f"Euler circuit: {circuit}")
    print(f"Euler path: {path}")
    print("All tests passed!")

if __name__ == "__main__": test()
