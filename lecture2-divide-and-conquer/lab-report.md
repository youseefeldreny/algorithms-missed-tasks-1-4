# Lecture 2 lab — merge sort and quicksort

## Task 2.3 — Lab (slide 92): build and measure

Brief: implement merge sort and quicksort with the last element as pivot, test empty, one element, duplicates, sorted and reversed arrays, time n = 10³ to 10⁶ and plot the results against n log n and n².

`sorting_lab.py`

```python
"""CS314 - Lecture 2 lab: build and measure merge sort and quicksort (last-element pivot)."""
import os
import random
import sys
import time
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.setrecursionlimit(300000)


def merge_sort(a):
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    return merge(merge_sort(a[:mid]), merge_sort(a[mid:]))


def merge(L, R):
    out, i, j = [], 0, 0
    while i < len(L) and j < len(R):
        if L[i] <= R[j]:
            out.append(L[i]); i += 1
        else:
            out.append(R[j]); j += 1
    return out + L[i:] + R[j:]


def partition(a, p, r):
    x = a[r]
    i = p - 1
    for j in range(p, r):
        if a[j] <= x:
            i += 1
            a[i], a[j] = a[j], a[i]
    a[i + 1], a[r] = a[r], a[i + 1]
    return i + 1


def quicksort(a, p=None, r=None):
    if p is None:
        p, r = 0, len(a) - 1
    if p < r:
        q = partition(a, p, r)
        quicksort(a, p, q - 1)
        quicksort(a, q + 1, r)
    return a


def merge_sort_trace(a, p, r, depth=0, log=None):
    """Record every call (p, q, r) of MERGE-SORT with 1-based indices."""
    if log is None:
        log = []
    if p < r:
        q = (p + r) // 2
        log.append(("divide", p, q, r))
        merge_sort_trace(a, p, q, depth + 1, log)
        merge_sort_trace(a, q + 1, r, depth + 1, log)
        log.append(("merge", p, q, r))
    return log


def main():
    print("== L2-9 correctness tests")
    cases = {
        "empty": [],
        "one element": [5],
        "duplicates": [4, 2, 4, 1, 2, 4],
        "sorted": [1, 2, 3, 4, 5],
        "reversed": [5, 4, 3, 2, 1],
        "all equal": [3, 3, 3, 3],
    }
    for name, arr in cases.items():
        ms = merge_sort(arr)
        qs = quicksort(list(arr))
        ok = ms == sorted(arr) == qs
        print(f"  {name:14s} merge={ms} quick={qs} -> {'OK' if ok else 'FAIL'}")

    print("\n== L2-5 MERGE-SORT divide/merge log for [9,4,7,1,6,3] (1-based)")
    a = [9, 4, 7, 1, 6, 3]
    for kind, p, q, r in merge_sort_trace(a, 1, len(a)):
        if kind == "divide":
            print(f"  divide  p={p} q={q} r={r}   A[{p}..{q}]={a[p-1:q]}  A[{q+1}..{r}]={a[q:r]}")
        else:
            print(f"  merge   p={p} q={q} r={r}   -> {sorted(a[p-1:r])}")
    print(f"  result {merge_sort(a)}")

    print("\n== L2-6 PARTITION on [3,8,2,5,1,4,7,6] (pivot = last element)")
    a = [3, 8, 2, 5, 1, 4, 7, 6]
    x = a[-1]
    i = -1
    print(f"  start {a}  pivot x = {x}, i = {i}")
    for j in range(len(a) - 1):
        cur = a[j]
        if cur <= x:
            i += 1
            a[i], a[j] = a[j], a[i]
            act = f"<= pivot: i becomes {i}, swap A[{i+1}] with A[{j+1}]"
        else:
            act = "> pivot: nothing moves"
        print(f"  j={j+1}: A[{j+1}]={cur} -> {act};  A={a}")
    a[i + 1], a[-1] = a[-1], a[i + 1]
    print(f"  place pivot: swap A[{i+2}] with A[{len(a)}] -> {a}, q = {i + 2}")

    print("\n== L2-9 measurements (median of 3, ms)")
    random.seed(11)
    sizes = [1000, 2000, 4000, 8000, 16000, 32000]
    small = [1000, 2000, 4000]
    res = {"merge": {}, "quick": {}, "quick_sorted": {}, "quick_reversed": {}}

    def t(fn, arr, reps=3):
        ts = []
        for _ in range(reps):
            b = list(arr)
            t0 = time.perf_counter()
            fn(b)
            ts.append((time.perf_counter() - t0) * 1000)
        ts.sort()
        return ts[len(ts) // 2]

    print(f"  {'n':>7} {'merge':>10} {'quick':>10} {'quick sorted':>14} {'quick reversed':>16}")
    for n in sizes:
        rnd = [random.randrange(n) for _ in range(n)]
        srt = list(range(n))
        rev = list(range(n, 0, -1))
        res["merge"][n] = t(merge_sort, rnd)
        res["quick"][n] = t(quicksort, rnd)
        if n in small:
            res["quick_sorted"][n] = t(quicksort, srt)
            res["quick_reversed"][n] = t(quicksort, rev)
        qs = f"{res['quick_sorted'][n]:.2f}" if n in small else "skip"
        qr = f"{res['quick_reversed'][n]:.2f}" if n in small else "skip"
        print(f"  {n:>7} {res['merge'][n]:>10.2f} {res['quick'][n]:>10.2f} {qs:>14} {qr:>16}")

    print("\n== L2-9 extrapolation for quicksort on sorted input at n = 10^6")
    n1, n2 = small[0], small[-1]
    ratio = res["quick_sorted"][n2] / res["quick_sorted"][n1]
    print(f"  n {n1}->{n2}: {res['quick_sorted'][n1]:.1f} ms -> {res['quick_sorted'][n2]:.1f} ms "
          f"({ratio:.1f}x for {n2//n1}x the size)")
    est = res["quick_sorted"][n2] * (10**6 / n2) ** 2 / 1000
    print(f"  quadratic estimate at n = 10^6: {est:,.0f} s (~{est/3600:.1f} hours)")

    fig, ax = plt.subplots(figsize=(7, 4.2))
    ax.plot(sizes, [res["merge"][n] for n in sizes], "o-", label="merge sort (random)")
    ax.plot(sizes, [res["quick"][n] for n in sizes], "s-", label="quicksort (random)")
    ax.plot(small, [res["quick_sorted"][n] for n in small], "^-", label="quicksort (sorted input)")
    ax.plot(small, [res["quick_reversed"][n] for n in small], "v-", label="quicksort (reversed input)")
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlabel("n (elements, log scale)")
    ax.set_ylabel("time (ms, log scale)")
    ax.set_title("Merge sort vs quicksort, last-element pivot")
    ax.legend(fontsize=8); ax.grid(alpha=0.3, which="both")
    fig.tight_layout()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figures")
    os.makedirs(out, exist_ok=True)
    fig.savefig(os.path.join(out, "l2_sorting_lab.png"), dpi=150)
    print("\n  plot -> figures/l2_sorting_lab.png")


if __name__ == "__main__":
    main()
```

Both sorts agree with Python's sorted() on all six test cases:

| Case | Input | Merge sort | Quicksort |
|---|---|---|---|
| empty | [] | [] | [] |
| one element | [5] | [5] | [5] |
| duplicates | [4, 2, 4, 1, 2, 4] | [1, 2, 2, 4, 4, 4] | [1, 2, 2, 4, 4, 4] |
| sorted | [1, 2, 3, 4, 5] | [1, 2, 3, 4, 5] | [1, 2, 3, 4, 5] |
| reversed | [5, 4, 3, 2, 1] | [1, 2, 3, 4, 5] | [1, 2, 3, 4, 5] |
| all equal | [3, 3, 3, 3] | [3, 3, 3, 3] | [3, 3, 3, 3] |

Times in milliseconds, median of three runs:

| n | merge sort | quicksort, random | quicksort, sorted | quicksort, reversed |
|---|---|---|---|---|
| 1,000 | 1.81 | 1.10 | 47.45 | 32.47 |
| 2,000 | 3.97 | 2.43 | 190.80 | 130.49 |
| 4,000 | 8.48 | 5.16 | 765.24 | 520.90 |
| 8,000 | 18.50 | 11.12 | — | — |
| 16,000 | 39.39 | 23.48 | — | — |
| 32,000 | 85.30 | 53.37 | — | — |

![Merge sort and quicksort on random input, and quicksort on sorted and reversed input.](../figures/l2_sorting_lab.png)

*Merge sort and quicksort on random input, and quicksort on sorted and reversed input.*

On random input both sorts follow n log n. Going from n = 1,000 to 32,000 multiplies the size by 32 and merge sort's time by 47, which is the n log n ratio, and quicksort is about 1.6 times faster because it works inside one array instead of building two new lists.

The last-element pivot is the problem. On sorted input the pivot is always the largest element, so PARTITION splits the array into 0 and n − 1 and the recursion becomes a chain of n calls. The cost turns quadratic: 47.5 ms at n = 1,000 and 765.2 ms at 4,000, a factor of 16.1 for four times the size. Extrapolating that to n = 10⁶ gives about 13 hours, so the two sorted columns stop at n = 4,000 instead of reaching the 10⁶ the brief asks for. A random or median-of-three pivot fixes it. Sorted input also makes the recursion n deep, so Python's default limit of 1,000 raises an error at n = 2,000 and the program raises the limit.

Merge sort keeps its Θ(n log n) on every input, which makes it the safer choice when the input order is unknown.
