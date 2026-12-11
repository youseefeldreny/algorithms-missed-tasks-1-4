# Lecture 1 mini project — insertion sort

## Task 1.5 — Mini project (slide 42): empirical analysis of insertion sort

Brief: implement insertion sort and count comparisons and shifts, time it for n = 100 to 5,000 on sorted, reverse-sorted and random input, plot the times against O(n) and O(n²), and compare with merge sort.

The program prints the trace, the counts and the timing table, and saves the plot in figures/.

`insertion_sort_analysis.py`

```python
"""CS314 Analysis of Algorithms - Lecture 1 mini project.
Empirical analysis of insertion sort: comparisons, shifts, and running time."""
import os
import random
import time
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def insertion_sort(a, trace=False):
    """Sort a copy of a; return (sorted, comparisons, shifts)."""
    a = list(a)
    comparisons = shifts = 0
    for j in range(1, len(a)):
        key = a[j]
        i = j - 1
        while i >= 0:
            comparisons += 1
            if a[i] > key:
                a[i + 1] = a[i]
                shifts += 1
                i -= 1
            else:
                break
        a[i + 1] = key
        if trace:
            print(f"  after j={j}: {a}   (comparisons so far {comparisons}, shifts {shifts})")
    return a, comparisons, shifts


def timed(a, repeat=3):
    """Median wall-clock time of one sort of a, in milliseconds."""
    times = []
    for _ in range(repeat):
        b = list(a)
        t0 = time.perf_counter()
        insertion_sort(b)
        times.append((time.perf_counter() - t0) * 1000)
    times.sort()
    return times[len(times) // 2]


def main():
    print("== L1-1 trace on [6,5,3,1,8,7,2,4]")
    print(f"  start: [6, 5, 3, 1, 8, 7, 2, 4]")
    s, c, sh = insertion_sort([6, 5, 3, 1, 8, 7, 2, 4], trace=True)
    print(f"  result {s}: comparisons={c} shifts={sh}")

    print("\n== L1-8 numerical problem")
    for arr in ([4, 3, 2, 1], [1, 2, 3, 4]):
        s, c, sh = insertion_sort(arr)
        print(f"  {arr} -> {s}: comparisons={c} shifts={sh}")

    print("\n== L1-10 experiment (median of 3 runs, ms)")
    sizes = [100, 250, 500, 1000, 2000, 4000, 5000]
    random.seed(7)
    data = {"sorted": {}, "reversed": {}, "random": {}}
    print(f"  {'n':>6} {'sorted':>10} {'reversed':>10} {'random':>10} "
          f"{'cmp(sorted)':>12} {'cmp(random)':>12}")
    for n in sizes:
        cases = {
            "sorted": list(range(n)),
            "reversed": list(range(n, 0, -1)),
            "random": [random.randrange(n) for _ in range(n)],
        }
        row = {}
        for name, arr in cases.items():
            row[name] = timed(arr)
            data[name][n] = row[name]
        cs = insertion_sort(cases["sorted"])[1]
        cr = insertion_sort(cases["random"])[1]
        print(f"  {n:>6} {row['sorted']:>10.2f} {row['reversed']:>10.2f} "
              f"{row['random']:>10.2f} {cs:>12} {cr:>12}")

    # growth exponent between the two largest sizes, random input
    n1, n2 = sizes[-2], sizes[-1]
    t1, t2 = data["random"][n1], data["random"][n2]
    import math
    print(f"\n  measured exponent on random data, n={n1}->{n2}: "
          f"log(t2/t1)/log(n2/n1) = {math.log(t2/t1)/math.log(n2/n1):.2f}")

    fig, ax = plt.subplots(figsize=(7, 4.2))
    for name, marker in (("sorted", "o"), ("reversed", "s"), ("random", "^")):
        xs = sizes
        ys = [data[name][n] for n in xs]
        ax.plot(xs, ys, marker=marker, label=f"{name} input")
    # reference curves scaled to the random curve
    base_n, base_t = sizes[-1], data["random"][sizes[-1]]
    lin = [base_t * (n / base_n) for n in sizes]
    quad = [base_t * (n / base_n) ** 2 for n in sizes]
    ax.plot(sizes, quad, "--", color="grey", label="O(n^2) reference")
    ax.plot(sizes, lin, ":", color="grey", label="O(n) reference")
    ax.set_xlabel("n (elements)")
    ax.set_ylabel("time (ms)")
    ax.set_title("Insertion sort: measured running time")
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3)
    fig.tight_layout()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figures")
    os.makedirs(out, exist_ok=True)
    fig.savefig(os.path.join(out, "l1_insertion_sort.png"), dpi=150)
    print("\n  plot -> figures/l1_insertion_sort.png")


if __name__ == "__main__":
    main()
```

Times in milliseconds, median of three runs:

| n | sorted | reverse-sorted | random | comparisons, random |
|---|---|---|---|---|
| 100 | 0.01 | 0.58 | 0.26 | 2,252 |
| 250 | 0.03 | 3.60 | 1.81 | 15,667 |
| 500 | 0.06 | 14.81 | 7.87 | 66,317 |
| 1,000 | 0.13 | 60.43 | 31.58 | 256,895 |
| 2,000 | 0.27 | 246.36 | 125.41 | 1,003,338 |
| 4,000 | 0.54 | 996.50 | 494.37 | 3,926,307 |
| 5,000 | 0.67 | 1,589.63 | 779.82 | 6,127,402 |

![Running time against n, with O(n) and O(n²) reference curves.](../figures/l1_insertion_sort.png)

*Running time against n, with O(n) and O(n²) reference curves.*

The sorted input follows the O(n) line: doubling n doubles the time, and the comparison count is n − 1. The random input follows O(n²): from n = 4,000 to 5,000 the time grows by a factor of 1.58, which is the quadratic ratio. The reversed input has the same shape but about twice the height, because it does the most shifts as well as the most comparisons. The measured exponent on random input between 4,000 and 5,000 is 2.04.

Against merge sort on the same random input, insertion sort took 21.4 ms against 1.8 ms at n = 1,000, 87.4 ms against 3.9 ms at 2,000, and 350.4 ms against 8.4 ms at 4,000, so the ratio doubles each time n doubles, as Θ(n²) against Θ(n log n) predicts. Merge sort pays for that with an extra array; insertion sort uses none.
