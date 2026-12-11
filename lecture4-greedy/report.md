# Lecture 4 mini project — Grade Sheets Combiner

## Task 4.2 — Mini project (slide 60, project 3): Grade Sheets Combiner

Brief: merge the section grade sheets at the lowest copying cost. In: sheet sizes 4, 6, 9, 2, 3. Out: the merge plan and the cost.

The program merges the two smallest sheets at every step, and also compares the greedy order with a left-to-right order and a largest-first order. It then checks the greedy answer against every possible merge tree.

`optimal_merge.py`

```python
"""CS314 - Lecture 4 project: Grade Sheets Combiner (optimal merge patterns).

Brief: lecture 4, slide 60, project 3 - merge the section grade sheets with the
least copying cost. Merging sizes x and y costs x + y pages."""
import heapq
from functools import lru_cache
from itertools import combinations


def greedy_merge(sizes):
    """Always merge the two smallest. Returns (total cost, merge plan)."""
    heap = list(sizes)
    heapq.heapify(heap)
    cost = 0
    plan = []
    while len(heap) > 1:
        x = heapq.heappop(heap)
        y = heapq.heappop(heap)
        cost += x + y
        plan.append((x, y, x + y, cost, sorted(heap + [x + y])))
        heapq.heappush(heap, x + y)
    return cost, plan


def fixed_order_merge(sizes):
    """Merge strictly left to right: ((a + b) + c) + d ..."""
    running = sizes[0]
    cost = 0
    plan = []
    for y in sizes[1:]:
        cost += running + y
        plan.append((running, y, running + y, cost))
        running += y
    return cost, plan


def largest_first_merge(sizes):
    """Merge the two largest each time (the bad greedy rule)."""
    work = sorted(sizes, reverse=True)
    cost = 0
    plan = []
    while len(work) > 1:
        x, y = work.pop(0), work.pop(0)
        cost += x + y
        plan.append((x, y, x + y, cost))
        work = sorted(work + [x + y], reverse=True)
    return cost, plan


@lru_cache(maxsize=None)
def best_cost(sizes):
    """Exhaustive optimum by dynamic programming over merge trees."""
    if len(sizes) <= 1:
        return 0
    best = None
    for i, j in combinations(range(len(sizes)), 2):
        rest = [sizes[t] for t in range(len(sizes)) if t not in (i, j)]
        merged = sizes[i] + sizes[j]
        cand = merged + best_cost(tuple(sorted(rest + [merged])))
        if best is None or cand < best:
            best = cand
    return best


def show(title, sizes):
    print(f"\n== {title} {sizes}")
    cost, plan = greedy_merge(sizes)
    for step, (x, y, s, run, left) in enumerate(plan, 1):
        print(f"  step {step}: merge {x} + {y} = {s}, running cost {run}, pool {left}")
    print(f"  greedy total = {cost}")
    lr, _ = fixed_order_merge(sizes)
    lf, _ = largest_first_merge(sizes)
    print(f"  left to right = {lr}   largest first = {lf}   "
          f"proved optimum = {best_cost(tuple(sorted(sizes)))}")
    return cost


def main():
    print("== Lecture example: five sections of 4, 6, 9, 2, 3 pages")
    show("sizes", [4, 6, 9, 2, 3])
    print("\n== Poll, slide 101: four lab reports of 3, 5, 7, 9 pages")
    show("sizes", [3, 5, 7, 9])
    print("\n== more random cases: greedy against the proved optimum")
    import random
    rng = random.Random(5)
    bad = 0
    for _ in range(200):
        n = rng.randint(2, 7)
        sizes = [rng.randint(1, 20) for _ in range(n)]
        g, _ = greedy_merge(sizes)
        o = best_cost(tuple(sorted(sizes)))
        if g != o:
            bad += 1
            print(f"  greedy {g} vs optimum {o} on {sizes}")
    print(f"  200 random cases, greedy differs from the optimum {bad} times")


if __name__ == "__main__":
    main()
```

The plan for the lecture's five sheets:

| Step | Merge | Cost | Pool after | Total |
|---|---|---|---|---|
| 1 | 2 + 3 = 5 | 5 | 4, 5, 6, 9 | 5 |
| 2 | 4 + 5 = 9 | 9 | 6, 9, 9 | 14 |
| 3 | 6 + 9 = 15 | 15 | 9, 15 | 29 |
| 4 | 9 + 15 = 24 | 24 | 24 | 53 |

Total cost 53 pages, the same number as slide 51.

| Order | Total cost |
|---|---|
| greedy, two smallest first | 53 |
| left to right (4, 6, 9, 2, 3) | 74 |
| largest first | 80 |

The greedy order saves 21 pages against left-to-right and 27 against largest-first. It is also the true minimum: the program enumerates every merge tree by dynamic programming and gets 53, and over 200 random inputs of 2 to 7 sheets the greedy cost matched the enumerated optimum every time. The cost of n sheets is O(n log n) with a heap.
