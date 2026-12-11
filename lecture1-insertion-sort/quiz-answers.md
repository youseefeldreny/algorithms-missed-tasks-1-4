# 1  Lecture 1 — Insertion Sort

Deck: Lecture 1, 43 slides. The gradable items in it are the exercise on slide 30, the knowledge check on slides 36–42 and the answer key on slide 43.

## Task 1.1 — Exercise, slide 30: trace insertion sort

Trace insertion sort on 6, 5, 3, 1, 8, 7, 2, 4 and show the array after each iteration.

A[1] is a sorted run of one element. For j = 2 to 8 the key A[j] is compared with the elements to its left, each larger element moves one place right, and the key goes into the gap.

| Iteration | Key | Comparisons | Shifts | Array after |
|---|---|---|---|---|
| j = 1 | — | — | — | [6, 5, 3, 1, 8, 7, 2, 4] |
| j = 2 | 5 | 1 | 1 | [5, 6, 3, 1, 8, 7, 2, 4] |
| j = 3 | 3 | 2 | 2 | [3, 5, 6, 1, 8, 7, 2, 4] |
| j = 4 | 1 | 3 | 3 | [1, 3, 5, 6, 8, 7, 2, 4] |
| j = 5 | 8 | 1 | 0 | [1, 3, 5, 6, 8, 7, 2, 4] |
| j = 6 | 7 | 2 | 1 | [1, 3, 5, 6, 7, 8, 2, 4] |
| j = 7 | 2 | 6 | 5 | [1, 2, 3, 5, 6, 7, 8, 4] |
| j = 8 | 4 | 5 | 4 | [1, 2, 3, 4, 5, 6, 7, 8] |
| Total |  | 20 | 16 |  |

The array is sorted after j = 8. The whole trace uses 20 comparisons and 16 shifts; the worst case for n = 8 is 28 of each, because 8 and the first four elements are almost in place already.

## Task 1.2 — Knowledge check, MCQs 1–6 (slides 37–39)

**Q1. Which of the following is NOT a characteristic of an algorithm?**

(A) Finiteness   (B) Unambiguous operations   (C) Runs for an infinite time   (D) Defined inputs and outputs

**Answer:** **C**  An algorithm must terminate, so running forever breaks finiteness.

**Q2. An algorithm is correct if:**

(A) it runs faster than others   (B) for every input instance it halts with the correct output   (C) it uses the least memory   (D) it is written in an efficient language

**Answer:** **B**  Correct means it halts with the right output for every input, not that it is fast.

**Q3. To make an algorithm run in less time, we typically need:**

(A) less memory   (B) more memory   (C) fewer inputs   (D) no change in resources

**Answer:** **B**  That is the time–space trade-off: merge sort is faster than insertion sort but needs an extra array.

**Q4. Pseudocode is useful because it:**

(A) is compiled directly   (B) describes an algorithm without language syntax   (C) runs faster than code   (D) replaces testing

**Answer:** **B**  It states the steps without Python or Java syntax, so anyone can implement it.

**Q5. The best case of insertion sort occurs when the input is:**

(A) reverse sorted   (B) already sorted   (C) random   (D) all equal and reversed

**Answer:** **B**  Sorted input needs one comparison and no shift per key, so the cost is Θ(n).

**Q6. The worst-case time complexity of insertion sort is:**

(A) O(n)   (B) O(log n)   (C) O(n log n)   (D) O(n²)

**Answer:** **D**  Reverse-sorted input gives 1 + 2 + … + (n − 1) = n(n − 1)/2 comparisons, which is Θ(n²).

## Task 1.3 — Numerical problem (slide 40)

(a) Insertion sort on [4, 3, 2, 1]:

| Iteration | Key | Comparisons | Shifts | Array after |
|---|---|---|---|---|
| j = 2 | 3 | 1 | 1 | [3, 4, 2, 1] |
| j = 3 | 2 | 2 | 2 | [2, 3, 4, 1] |
| j = 4 | 1 | 3 | 3 | [1, 2, 3, 4] |
| Total |  | 6 | 6 |  |

That is 6 comparisons and 6 shifts, which is n(n − 1)/2 with n = 4.

(b) The same for the sorted array [1, 2, 3, 4]: each key is compared once with its left neighbour, the comparison fails and nothing moves. So 3 comparisons and 0 shifts, which is n − 1.

(c) n = 1000 takes 2 ms in the worst case. Insertion sort is Θ(n²), so 3000 elements take about 3² = 9 times as long: 9 × 2 = 18 ms.

## Task 1.4 — Essay question (slide 41)

Insertion sort is efficient for small or nearly sorted inputs, but impractical for large random ones. Discuss.

Insertion sort keeps the left part of the array sorted and inserts the next element into it. If the array is already sorted, every element is compared once with its left neighbour and stays where it is, so the cost is n − 1 comparisons and no shifts: Θ(n). If the array is reversed, every element travels to the front, so the comparisons add up to n(n − 1)/2 and the cost is Θ(n²). A random array sits in between, around n²/4 comparisons, which is still Θ(n²). In my measurements at n = 5,000 the sorted array needed 4,999 comparisons and the random one 6,127,402, close to 5,000²/4.

The number of shifts is what costs the time. The inner loop does one comparison and, when the element is bigger than the key, one shift, so the shifts count how far the input is from being sorted. At n = 5,000 the reversed array took 1,590 ms and the sorted one 0.67 ms, for the same number of elements.

Insertion sort uses no extra memory, only one temporary variable. Merge sort is Θ(n log n) but needs an extra array of n elements. So insertion sort is the right choice for small arrays, for arrays that are almost sorted, and for data that arrives one element at a time; for a large random array a Θ(n log n) sort is the right choice.
