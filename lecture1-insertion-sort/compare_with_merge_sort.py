"""Lecture 1 mini project, last step: compare insertion sort with merge sort."""
import random
import time


def insertion_sort(a):
    a = list(a)
    for j in range(1, len(a)):
        key = a[j]
        i = j - 1
        while i >= 0 and a[i] > key:
            a[i + 1] = a[i]
            i -= 1
        a[i + 1] = key
    return a


def merge_sort(a):
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    L, R = merge_sort(a[:mid]), merge_sort(a[mid:])
    out, i, j = [], 0, 0
    while i < len(L) and j < len(R):
        if L[i] <= R[j]:
            out.append(L[i]); i += 1
        else:
            out.append(R[j]); j += 1
    return out + L[i:] + R[j:]


def t(fn, arr, reps=3):
    ts = []
    for _ in range(reps):
        b = list(arr)
        t0 = time.perf_counter()
        fn(b)
        ts.append((time.perf_counter() - t0) * 1000)
    return sorted(ts)[1]


def main():
    random.seed(21)
    print(f"  {'n':>6} {'insertion':>11} {'merge':>9} {'ratio':>7}")
    for n in (1000, 2000, 4000):
        arr = [random.randrange(n) for _ in range(n)]
        ti = t(insertion_sort, arr)
        tm = t(merge_sort, arr)
        print(f"  {n:>6} {ti:>11.1f} {tm:>9.1f} {ti/tm:>7.1f}x")
    n = 20000
    arr = [random.randrange(n) for _ in range(n)]
    tm = t(merge_sort, arr)
    print(f"  {n:>6} {'(too slow)':>11} {tm:>9.1f}")
    print(f"  insertion sort at n=20000 estimated: "
          f"{t(insertion_sort, arr[:4000]) * (20000/4000)**2 / 1000:.1f} s")


if __name__ == "__main__":
    main()
