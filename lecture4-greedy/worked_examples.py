"""Lecture 4: re-compute the six worked examples of the lecture from their data."""
import heapq


def activity_selection(requests):
    """requests: (name, start, finish). Earliest finish first."""
    order = sorted(requests, key=lambda r: r[2])
    chosen = [order[0]]
    for name, s, f in order[1:]:
        if s >= chosen[-1][2]:
            chosen.append((name, s, f))
    return chosen


def fractional_knapsack(topics, capacity):
    """topics: (name, hours, marks). Best marks per hour first."""
    order = sorted(topics, key=lambda t: t[2] / t[1], reverse=True)
    left, total, plan = capacity, 0.0, []
    for name, w, v in order:
        take = min(w, left)
        total += take * (v / w)
        plan.append((name, take, take * (v / w)))
        left -= take
        if left == 0:
            break
    return total, plan


def huffman(freqs):
    heap = [(f, i, (s,)) for i, (s, f) in enumerate(freqs.items())]
    heapq.heapify(heap)
    codes = {s: "" for s in freqs}
    while len(heap) > 1:
        f1, _, g1 = heapq.heappop(heap)
        f2, _, g2 = heapq.heappop(heap)
        for s in g1:
            codes[s] = "0" + codes[s]
        for s in g2:
            codes[s] = "1" + codes[s]
        heapq.heappush(heap, (f1 + f2, len(codes) + f1 + f2, g1 + g2))
    bits = sum(freqs[s] * len(c) for s, c in codes.items())
    return codes, bits


def dijkstra(edges, source):
    graph = {}
    for u, v, w in edges:
        graph.setdefault(u, []).append((v, w))
        graph.setdefault(v, []).append((u, w))
    dist = {v: float("inf") for v in graph}
    dist[source] = 0
    prev = {v: None for v in graph}
    heap = [(0, source)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue
        for v, w in graph[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                prev[v] = u
                heapq.heappush(heap, (dist[v], v))
    return dist, prev


print("== activity selection: 8 lecture requests")
req = [("a1", 8, 10), ("a2", 9, 11), ("a3", 10, 12), ("a4", 11, 13),
       ("a5", 12, 14), ("a6", 9, 14), ("a7", 13, 16), ("a8", 14, 16)]
ch = activity_selection(req)
print(f"  chosen {[c[0] for c in ch]} -> {len(ch)} lectures")

print("\n== fractional knapsack: 10 study hours")
topics = [("A", 6, 66), ("B", 5, 50), ("C", 5, 45)]
total, plan = fractional_knapsack(topics, 10)
for name, take, gain in plan:
    print(f"  {name}: {take:g} h -> {gain:g} marks")
print(f"  total = {total:g} marks")

print("\n== huffman coding: 5 session types per 100 slots")
codes, bits = huffman({"L": 40, "B": 25, "S": 15, "Q": 12, "X": 8})
print(f"  codes {codes}")
print(f"  total = {bits} bits (fixed length: 300)")

print("\n== campus network: shortest paths")
edges = [("A", "B", 4), ("A", "C", 3), ("B", "C", 2), ("B", "D", 7),
         ("C", "D", 5), ("C", "E", 8), ("D", "E", 2), ("D", "F", 6), ("E", "F", 3)]
dist, prev = dijkstra(edges, "A")
print(f"  shortest distances from A: {dist}")
path, x = [], "F"
while x:
    path.append(x)
    x = prev[x]
print(f"  path A -> F: {' -> '.join(reversed(path))} (distance {dist['F']})")

print("\n== quicksort recursion depth on sorted input (default limit 1000)")
import sys
sys.setrecursionlimit(1000)
def partition(a, p, r):
    x = a[r]; i = p - 1
    for j in range(p, r):
        if a[j] <= x:
            i += 1; a[i], a[j] = a[j], a[i]
    a[i + 1], a[r] = a[r], a[i + 1]
    return i + 1
def quicksort(a, p, r):
    if p < r:
        q = partition(a, p, r)
        quicksort(a, p, q - 1)
        quicksort(a, q + 1, r)
try:
    quicksort(list(range(2000)), 0, 1999)
    print("  n=2000 sorted: no error")
except RecursionError:
    print("  n=2000 sorted: RecursionError (depth n = 2000 > limit 1000)")
