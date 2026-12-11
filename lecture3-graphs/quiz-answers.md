# 3  Lecture 3 — Graphs: BFS and DFS

Deck: Lecture 3, 90 slides. The gradable items are the lab on slide 68, the knowledge check on slides 69–70, the answer key on slide 71 and the project briefs on slides 81–86.

## Task 3.1 — Knowledge check, MCQs 1–4 (slide 69)

**Q1. BFS uses which data structure?**

(A) Stack   (B) Queue   (C) Heap   (D) Hash table

**Answer:** **B**  First in, first out gives the layer-by-layer order.

**Q2. BFS time with adjacency lists?**

(A) O(V)   (B) O(V + E)   (C) O(V · E)   (D) O(V²)

**Answer:** **B**  Each vertex enters the queue once and each adjacency list is walked once.

**Q3. A back edge in DFS means…**

(A) The graph is a tree   (B) There is a cycle   (C) The graph is disconnected   (D) The graph is bipartite

**Answer:** **B**  A back edge goes to a vertex that is still grey, which closes a cycle.

**Q4. A topological order exists for…**

(A) Any directed graph   (B) A DAG only   (C) Undirected graphs   (D) Complete graphs

**Answer:** **B**  A directed cycle cannot be ordered, because each of its vertices would have to come before the next.

## Task 3.2 — Knowledge check, exercises 5–8 (slide 70)

### 5. BFS on the undirected graph

Graph: 1: 2, 3 · 2: 1, 4 · 3: 1, 4 · 4: 2, 3, 5 · 5: 4. Source 1, neighbours in numeric order, and a vertex is marked when it is enqueued.

| Step | Dequeued | Neighbours | Distances set | Queue |
|---|---|---|---|---|
| init | — | — | d[1] = 0 | [1] |
| 1 | 1 | 2, 3 new | d[2] = 1, d[3] = 1 | [2, 3] |
| 2 | 2 | 1 seen, 4 new | d[4] = 2 | [3, 4] |
| 3 | 3 | 1 seen, 4 seen | — | [4] |
| 4 | 4 | 2, 3 seen, 5 new | d[5] = 3 | [5] |
| 5 | 5 | 4 seen | — | [] |

Answer: order 1, 2, 3, 4, 5; distances d[1] = 0, d[2] = 1, d[3] = 1, d[4] = 2, d[5] = 3; parents π[2] = 1, π[3] = 1, π[4] = 2, π[5] = 4.

### 6. DFS on the directed graph, discovery and finish times

Graph: 1 → 2, 1 → 3, 2 → 4, 3 → 4, 4 → 5, neighbours in numeric order.

| Clock | Event | Time | Edge |
|---|---|---|---|
| 1 | discover 1 | d[1] = 1 | — |
| 2 | discover 2 | d[2] = 2 | 1 → 2 tree |
| 3 | discover 4 | d[4] = 3 | 2 → 4 tree |
| 4 | discover 5 | d[5] = 4 | 4 → 5 tree |
| 5 | finish 5 | f[5] = 5 | — |
| 6 | finish 4 | f[4] = 6 | — |
| 7 | finish 2 | f[2] = 7 | — |
| 8 | discover 3 | d[3] = 8 | 1 → 3 tree |
| 9 | finish 3 (4 is already black) | f[3] = 9 | 3 → 4 forward |
| 10 | finish 1 | f[1] = 10 | — |

Answer: 1: 1/10, 2: 2/7, 3: 8/9, 4: 3/6, 5: 4/5. There is no back edge, so the graph is a DAG.

### 7. Topological order of the same graph

Ordering the vertices by decreasing finish time gives f: 1 = 10, 3 = 9, 2 = 7, 4 = 6, 5 = 5, so the order is 1, 3, 2, 4, 5. Every edge points forward in it. The order is not unique; 1, 2, 3, 4, 5 works too.

### 8. Why BFS gives shortest paths and DFS does not

BFS finishes every vertex at distance k before it looks at distance k + 1, so the first time it reaches a vertex it has used the fewest edges and that distance is final. DFS follows one branch to the end, so the first path it finds can be long.

Counterexample: a triangle A, B, C with edges A–B, B–C, A–C. DFS from A that takes B first reaches C in two edges, although A–C is one edge. BFS reaches C in one.
