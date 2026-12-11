"""CS314 - Lecture 3 mini project: Word Ladder (BFS on a word graph).

Brief: lecture 3, slide 81. Words are vertices, an edge joins two words that
differ in exactly one letter, BFS gives the shortest ladder."""
from collections import deque, defaultdict


WORDS = """
hit hot dot dog lot log cog cot cut but bug bag big dig pig pin pen ten den
den men man can cane care card ward warm worm word wood good gold cold cord
cord core bore born barn yarn earn year hear near neat seat set sit sat mat
map cap cop top tap tip tin ton won wan win wit bit fit fat far car bar bat
cat hat rat rot rob cob sob sub sun run bun fun fan fin fig wig
""".split()


def build_graph(words):
    """Bucket words by wildcard pattern: h*t, *it, hi* ... avoids O(n^2) pairs."""
    buckets = defaultdict(list)
    for w in words:
        for i in range(len(w)):
            buckets[w[:i] + "*" + w[i + 1:]].append(w)
    graph = defaultdict(set)
    for group in buckets.values():
        for i in range(len(group)):
            for j in range(i + 1, len(group)):
                a, b = group[i], group[j]
                graph[a].add(b)
                graph[b].add(a)
    return graph


def word_ladder(graph, start, goal):
    """Shortest ladder from start to goal, or None. Parent pointers rebuild the path."""
    if start not in graph or goal not in graph:
        return None
    parent = {start: None}
    q = deque([start])
    while q:
        u = q.popleft()
        if u == goal:
            path = []
            while u is not None:
                path.append(u)
                u = parent[u]
            return path[::-1]
        for v in sorted(graph[u]):
            if v not in parent:
                parent[v] = u
                q.append(v)
    return None


def longest_shortest_ladder(graph):
    """The pair with the longest shortest ladder (the brief's extension)."""
    best = (None, None, [])
    for s in sorted(graph):
        dist = {s: 0}
        parent = {s: None}
        q = deque([s])
        while q:
            u = q.popleft()
            for v in sorted(graph[u]):
                if v not in dist:
                    dist[v] = dist[u] + 1
                    parent[v] = u
                    q.append(v)
        for t, d in dist.items():
            if d > len(best[2]) - 1:
                path = []
                x = t
                while x is not None:
                    path.append(x)
                    x = parent[x]
                best = (s, t, path[::-1])
    return best


def main():
    graph = build_graph(WORDS)
    print(f"== word list: {len(WORDS)} words, {sum(len(v) for v in graph.values())//2} edges")
    print(f"  'hit' neighbours: {sorted(graph['hit'])}")
    path = word_ladder(graph, "hit", "cog")
    print(f"\n== hit -> cog")
    print(f"  ladder: {' -> '.join(path)}  ({len(path)} words, {len(path)-1} changes)")

    for a, b in [("hit", "cog"), ("cold", "warm"), ("cat", "dog"), ("big", "sit")]:
        p = word_ladder(graph, a, b)
        print(f"  {a} -> {b}: {' -> '.join(p) if p else 'no ladder'}")

    s, t, best = longest_shortest_ladder(graph)
    print(f"\n== extension: longest shortest ladder in this list")
    print(f"  {s} -> {t}: {' -> '.join(best)} ({len(best)-1} changes)")

    print("\n== edge cases")
    print(f"  word not in list: {word_ladder(graph, 'hit', 'zzz')}")
    print(f"  same word: {word_ladder(graph, 'hit', 'hit')}")
    print(f"  no path, different word lengths: {word_ladder(graph, 'hit', 'earn')}")


if __name__ == "__main__":
    main()
