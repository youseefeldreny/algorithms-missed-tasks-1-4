"""CS314 - Lecture 2 mini project (intermediate): hybrid sort, find the cutoff k.
Merge sort above k elements, insertion sort below k."""
import random
import sys
import time

sys.setrecursionlimit(300000)


def insertion_sort(a, lo, hi):
    for j in range(lo + 1, hi):
        key = a[j]
        i = j - 1
        while i >= lo and a[i] > key:
            a[i + 1] = a[i]
            i -= 1
        a[i + 1] = key


def merge(a, lo, mid, hi):
    L = a[lo:mid]
    R = a[mid:hi]
    i = j = 0
    k = lo
    while i < len(L) and j < len(R):
        if L[i] <= R[j]:
            a[k] = L[i]; i += 1
        else:
            a[k] = R[j]; j += 1
        k += 1
    while i < len(L):
        a[k] = L[i]; i += 1; k += 1
    while j < len(R):
        a[k] = R[j]; j += 1; k += 1


def hybrid(a, lo, hi, k):
    if hi - lo <= k:
        insertion_sort(a, lo, hi)
        return
    mid = (lo + hi) // 2
    hybrid(a, lo, mid, k)
    hybrid(a, mid, hi, k)
    merge(a, lo, mid, hi)


def sort_with(a, k):
    b = list(a)
    hybrid(b, 0, len(b), k)
    return b


def median_time(a, k, reps=5):
    ts = []
    for _ in range(reps):
        b = list(a)
        t0 = time.perf_counter()
        hybrid(b, 0, len(b), k)
        ts.append((time.perf_counter() - t0) * 1000)
    ts.sort()
    return ts[len(ts) // 2]


def main():
    random.seed(3)
    n = 20000
    data = {
        "random": [random.randrange(n) for _ in range(n)],
        "sorted": list(range(n)),
        "reversed": list(range(n, 0, -1)),
    }
    ks = [1, 4, 8, 16, 24, 32, 48, 64, 96, 128, 256, 512]

    for k in ks:
        assert sort_with(data["random"], k) == sorted(data["random"]), k
    print("correctness: every cutoff k sorts correctly (checked against sorted())")

    print(f"\n== hybrid sort on n = {n} (median of 5 runs, ms)")
    print(f"  {'k':>4} {'random':>9} {'sorted':>9} {'reversed':>9}")
    table = {}
    for k in ks:
        row = {name: median_time(arr, k) for name, arr in data.items()}
        table[k] = row
        print(f"  {k:>4} {row['random']:>9.1f} {row['sorted']:>9.1f} {row['reversed']:>9.1f}")

    best = min(ks, key=lambda k: table[k]["random"])
    print(f"\n  best k on random input: k = {best} ({table[best]['random']:.1f} ms)")
    print(f"  pure merge sort (k = 1) on random input: {table[1]['random']:.1f} ms")
    print(f"  speed-up: {table[1]['random'] / table[best]['random']:.2f}x")

    for m in (5000, 50000):
        arr = [random.randrange(m) for _ in range(m)]
        scores = {k: median_time(arr, k, reps=3) for k in ks}
        b = min(ks, key=lambda k: scores[k])
        print(f"  n = {m}: best k = {b} ({scores[b]:.1f} ms; k=1 gives {scores[1]:.1f} ms)")


if __name__ == "__main__":
    main()
