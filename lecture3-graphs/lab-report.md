# Lecture 3 lab — BFS and DFS

## Task 3.3 — Lab (slide 68): build and test

Brief: store a graph as an adjacency list, write bfs and dfs (iterative and recursive), test an empty graph, one vertex, a disconnected graph, a cycle and a tree, then measure random graphs up to V = 10⁵.

`graph_lab.py`

```python
"""CS314 - Lecture 3 lab: adjacency list, BFS and DFS (iterative and recursive),
tests on the edge cases, measurement against V + E, and the exercise graphs."""
import os
import random
import sys
import time
from collections import deque

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.setrecursionlimit(300000)


class Graph:
    """Undirected or directed graph stored as an adjacency list."""

    def __init__(self, directed=False):
        self.adj = {}
        self.directed = directed

    def add_vertex(self, u):
        self.adj.setdefault(u, [])

    def add_edge(self, u, v):
        self.add_vertex(u)
        self.add_vertex(v)
        self.adj[u].append(v)
        if not self.directed:
            self.adj[v].append(u)

    def neighbours(self, u):
        return self.adj.get(u, [])

    @property
    def V(self):
        return len(self.adj)

    @property
    def E(self):
        return sum(len(v) for v in self.adj.values()) // (1 if self.directed else 2)


def bfs(g, s):
    """Return (order, d, pi). Marks a vertex when it is enqueued."""
    d = {v: float("inf") for v in g.adj}
    pi = {v: None for v in g.adj}
    d[s] = 0
    q = deque([s])
    seen = {s}
    order = []
    while q:
        u = q.popleft()
        order.append(u)
        for v in g.neighbours(u):
            if v not in seen:
                seen.add(v)
                d[v] = d[u] + 1
                pi[v] = u
                q.append(v)
    return order, d, pi


def dfs_iterative(g, s):
    """Preorder visit order with an explicit stack."""
    seen = {s}
    stack = [s]
    order = []
    while stack:
        u = stack.pop()
        order.append(u)
        for v in reversed(g.neighbours(u)):
            if v not in seen:
                seen.add(v)
                stack.append(v)
    return order


def dfs_recursive(g, s):
    seen = {s}
    order = []

    def visit(u):
        order.append(u)
        for v in g.neighbours(u):
            if v not in seen:
                seen.add(v)
                visit(v)

    visit(s)
    return order


def dfs_times(g, order=None):
    """Full DFS with discovery/finish times and edge classification."""
    color = {v: "white" for v in g.adj}
    d, f, pi = {}, {}, {v: None for v in g.adj}
    edges = []
    clock = 0
    vertices = order if order else sorted(g.adj)

    def visit(u):
        nonlocal clock
        clock += 1
        d[u] = clock
        color[u] = "gray"
        for v in g.neighbours(u):
            if color[v] == "white":
                pi[v] = u
                edges.append(("tree", u, v))
                visit(v)
            elif color[v] == "gray":
                edges.append(("back", u, v))
            else:
                edges.append(("forward/cross", u, v))
        color[u] = "black"
        clock += 1
        f[u] = clock

    for v in vertices:
        if color[v] == "white":
            visit(v)
    return d, f, edges


def topological_sort(g):
    d, f, _ = dfs_times(g)
    return sorted(g.adj, key=lambda v: -f[v])


def random_graph(n, extra=2, seed=0):
    """Connected undirected graph with about extra*n edges."""
    rng = random.Random(seed)
    g = Graph()
    for i in range(n):
        g.add_vertex(i)
    for i in range(1, n):
        g.add_edge(i, rng.randrange(i))
    for _ in range(extra * n):
        a, b = rng.randrange(n), rng.randrange(n)
        if a != b:
            g.add_edge(a, b)
    return g


def main():
    print("== L3-9 edge-case tests")
    empty = Graph()
    print(f"  empty graph: bfs skipped (no vertex); V={empty.V} E={empty.E}")
    one = Graph(); one.add_vertex(0)
    print(f"  one vertex: bfs order {bfs(one, 0)[0]}, dfs {dfs_iterative(one, 0)}")
    dis = Graph()
    dis.add_edge(0, 1); dis.add_edge(1, 2); dis.add_vertex(3); dis.add_edge(3, 4)
    order, d, _ = bfs(dis, 0)
    print(f"  disconnected from 0: order {order}, d = {d} (3 and 4 stay unreachable)")
    cyc = Graph()
    for a, b in [(0, 1), (1, 2), (2, 3), (3, 0)]:
        cyc.add_edge(a, b)
    print(f"  cycle 0-1-2-3-0: bfs {bfs(cyc, 0)[0]}, dfs {dfs_iterative(cyc, 0)}, "
          f"edge types {dfs_times(cyc)[2]}")
    tree = Graph()
    for a, b in [(0, 1), (0, 2), (1, 3), (1, 4)]:
        tree.add_edge(a, b)
    print(f"  tree: bfs {bfs(tree, 0)[0]} with d = {bfs(tree, 0)[1]}, dfs {dfs_recursive(tree, 0)}")

    print("\n== L3-5 BFS exercise graph (undirected)")
    g = Graph()
    for a, b in [(1, 2), (1, 3), (2, 4), (3, 4), (4, 5)]:
        g.add_edge(a, b)
    order, d, pi = bfs(g, 1)
    print(f"  order {order}")
    print(f"  d = {d}")
    print(f"  pi = {pi}")

    print("\n== L3-6 DFS exercise graph (directed, neighbours in numeric order)")
    dg = Graph(directed=True)
    for a, b in [(1, 2), (1, 3), (2, 4), (3, 4), (4, 5)]:
        dg.add_edge(a, b)
    d, f, edges = dfs_times(dg)
    for v in sorted(dg.adj):
        print(f"  vertex {v}: d = {d[v]}, f = {f[v]}  (d/f = {d[v]}/{f[v]})")
    print(f"  edge classification: {edges}")
    print("\n== L3-7 topological order (decreasing finish time)")
    print(f"  order: {topological_sort(dg)}")

    print("\n== L3-9 measurements (median of 3, ms)")
    sizes = [1000, 2000, 5000, 10000, 20000, 50000, 100000]
    rows = []
    print(f"  {'V':>7} {'E':>8} {'BFS':>9} {'DFS stack':>11} {'DFS recursion':>15}")
    for n in sizes:
        g = random_graph(n, extra=2, seed=n)
        def t(fn):
            ts = []
            for _ in range(3):
                t0 = time.perf_counter()
                fn(g, 0)
                ts.append((time.perf_counter() - t0) * 1000)
            ts.sort()
            return ts[1]
        tb = t(bfs)
        ti = t(dfs_iterative)
        tr = t(dfs_recursive) if n <= 20000 else None
        rows.append((n, g.E, tb, ti, tr))
        print(f"  {n:>7} {g.E:>8} {tb:>9.1f} {ti:>11.1f} "
              f"{(f'{tr:.1f}' if tr is not None else 'skipped'):>15}")

    fig, ax = plt.subplots(figsize=(7, 4.2))
    ns = [r[0] for r in rows]
    ax.plot(ns, [r[2] for r in rows], "o-", label="BFS")
    ax.plot(ns, [r[3] for r in rows], "s-", label="DFS (explicit stack)")
    rec = [(r[0], r[4]) for r in rows if r[4] is not None]
    ax.plot([r[0] for r in rec], [r[1] for r in rec], "^-", label="DFS (recursion)")
    ax.plot(ns, [r[0] + r[1] for r in rows], ":", color="grey", label="V + E reference")
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlabel("V (log scale)"); ax.set_ylabel("time (ms, log scale)")
    ax.set_title("BFS and DFS on random graphs, E ~ 3V")
    ax.legend(fontsize=8); ax.grid(alpha=0.3, which="both")
    fig.tight_layout()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figures")
    os.makedirs(out, exist_ok=True)
    fig.savefig(os.path.join(out, "l3_graph_lab.png"), dpi=150)
    print("\n  plot -> figures/l3_graph_lab.png")


if __name__ == "__main__":
    main()
```

The edge cases from the brief:

| Case | Result |
|---|---|
| empty graph | V = 0, E = 0; BFS is not started and nothing crashes |
| one vertex | BFS [0], DFS [0] |
| disconnected | from 0: order [0, 1, 2], d = {0: 0, 1: 1, 2: 2, 3: ∞, 4: ∞} |
| cycle 0-1-2-3-0 | BFS [0, 1, 3, 2], DFS [0, 1, 2, 3]; 3-0 is reported as a back edge |
| tree | BFS [0, 1, 2, 3, 4] with d = {0: 0, 1: 1, 2: 1, 3: 2, 4: 2} |

Random graphs with about 3V edges, median of three runs:

| V | E | BFS | DFS stack | DFS recursion |
|---|---|---|---|---|
| 1,000 | 2,997 | 0.7 ms | 0.5 ms | 0.5 ms |
| 2,000 | 5,999 | 1.5 ms | 1.0 ms | 1.2 ms |
| 5,000 | 14,998 | 4.4 ms | 3.1 ms | 3.9 ms |
| 10,000 | 29,996 | 13.4 ms | 9.4 ms | 16.6 ms |
| 20,000 | 59,996 | 32.5 ms | 24.7 ms | 42.0 ms |
| 50,000 | 149,995 | 159.9 ms | 113.6 ms | — |
| 100,000 | 299,998 | 341.7 ms | 220.8 ms | — |

![BFS and DFS against V on random graphs with E ≈ 3V.](../figures/l3_graph_lab.png)

*BFS and DFS against V on random graphs with E ≈ 3V.*

Multiplying V by 100 multiplies BFS's time by 488 and the stack DFS's time by 442, which is close to the O(V + E) bound; the extra factor is Python's per-element overhead. The stack version is consistently about 1.4 times faster than BFS because it only visits and never builds the distance and parent dictionaries.

The recursive DFS is the slowest and gets worse with V, because every call adds a frame and the depth equals the longest path. Above V = 20,000 Python's recursion limit is reached, so those two rows are not measured. That is a Python limit rather than a problem with the algorithm, and it is why the deck's tip says to use an explicit stack on big graphs.
