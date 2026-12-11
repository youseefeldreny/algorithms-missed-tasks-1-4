# 4  Lecture 4 — Greedy Algorithms

Deck: Lecture 4, 106 slides. This deck has no multiple-choice and no written exercise; the only quiz item is the poll on slide 101. The rest of its gradable work is the project list on slides 21, 33, 47, 60, 97 and 98. The six worked examples of the lecture are recomputed in table 4.1 so that the lecture's numbers are covered too.

**ببساطة: اختار الأحسن دلوقتي، متغيّرش رأيك، وكرر على اللي فضل.**

## Task 4.1 — Quiz (slides 101–102): merging four lab reports

Four lab reports of 3, 5, 7 and 9 pages are merged two at a time, and merging x and y costs x + y. What is the minimum total cost?  (A) 47  (B) 48  (C) 44  (D) 24

The rule is to merge the two smallest files at every step, because a file is copied once for every level below the root of the merge tree.

| Step | Merge | Cost | Files left | Total |
|---|---|---|---|---|
| 1 | 3 + 5 = 8 | 8 | 7, 8, 9 | 8 |
| 2 | 7 + 8 = 15 | 15 | 9, 15 | 23 |
| 3 | 9 + 15 = 24 | 24 | 24 | 47 |

Answer: A, 47.

B, 48, is the balanced tree: (3 + 5) = 8 and (7 + 9) = 16, then 8 + 16 = 24, which costs 8 + 16 + 24 = 48. It looks neater but it puts 7 and 9 one level deeper than they need to be. C, 44, is below the true minimum, and D, 24, is only the size of the last merge.

### Table 4.1 — the lecture's six worked examples

Recomputed from the lecture's own data by worked_examples.py:

| Problem | Rule | Data | Result |
|---|---|---|---|
| Activity selection | earliest finish first | 8 lecture requests | 4 lectures: a1, a3, a5, a8 |
| Fractional knapsack | best marks per hour | 10 study hours, topics A, B, C | 106 marks (A 6 h, B 4 of 5 h) |
| Huffman coding | merge the two rarest | L 40, B 25, S 15, Q 12, X 8 | 215 bits; L = 0, B = 10, S = 110, Q = 1111, X = 1110 |
| Optimal merge | merge the two smallest | sheets 4, 6, 9, 2, 3 | 53 pages |
| Kruskal and Prim | lightest safe cable | 6 buildings, 9 cables | 5 cables, cost 15 |
| Dijkstra | closest unsettled building | from Server Room A | F = 13, via A → C → D → E → F |
