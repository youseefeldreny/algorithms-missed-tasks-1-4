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
