# 2  Lecture 2 — Divide and Conquer: Merge Sort and Quicksort

Deck: Lecture 2, 102 slides. The gradable items are the lab on slide 92, the knowledge check on slides 93–94, the answer key on slide 95 and the project list on slides 97–98.

## Task 2.1 — Knowledge check, MCQs 1–4 (slide 93)

**Q1. A recurrence for merge sort is…**

(A) T(n) = T(n−1) + n   (B) T(n) = 2T(n/2) + n   (C) T(n) = T(n/2) + 1   (D) T(n) = 3T(n/2) + n

**Answer:** **B**  Two calls on half the input, and the merge costs n, so T(n) = 2T(n/2) + n.

**Q2. Quicksort worst case is…**

(A) Θ(n)   (B) Θ(n log n)   (C) Θ(n²)   (D) Θ(log n)

**Answer:** **C**  With the last element as pivot, sorted input splits 0 and n − 1, so T(n) = T(n−1) + Θ(n) = Θ(n²).

**Q3. Which sort is stable?**

(A) Merge sort   (B) Quicksort (as given)   (C) Neither   (D) Both

**Answer:** **A**  Merge takes from the left run when the keys are equal, so equal keys keep their order.

**Q4. Binary search needs…**

(A) Any array   (B) A sorted array   (C) Distinct keys   (D) Even length

**Answer:** **B**  Throwing away half the array only works when the order is known.

## Task 2.2 — Knowledge check, exercises 5–8 (slide 94)

### 5. Trace MERGE-SORT on [9, 4, 7, 1, 6, 3]

Indices are 1-based and q = ⌊(p + r)/2⌋, as in the lecture's pseudocode.

| Call | p | q | r | Parts | Result |
|---|---|---|---|---|---|
| MERGE-SORT(A,1,6) | 1 | 3 | 6 | [9,4,7] and [1,6,3] | — |
| MERGE-SORT(A,1,3) | 1 | 2 | 3 | [9,4] and [7] | — |
| MERGE-SORT(A,1,2) | 1 | 1 | 2 | [9] and [4] | — |
| MERGE(A,1,1,2) | 1 | 1 | 2 | [9] and [4] | [4, 9] |
| MERGE(A,1,2,3) | 1 | 2 | 3 | [4,9] and [7] | [4, 7, 9] |
| MERGE-SORT(A,4,6) | 4 | 5 | 6 | [1,6] and [3] | — |
| MERGE-SORT(A,4,5) | 4 | 4 | 5 | [1] and [6] | — |
| MERGE(A,4,4,5) | 4 | 4 | 5 | [1] and [6] | [1, 6] |
| MERGE(A,4,5,6) | 4 | 5 | 6 | [1,6] and [3] | [1, 3, 6] |
| MERGE(A,1,3,6) | 1 | 3 | 6 | [4,7,9] and [1,3,6] | [1, 3, 4, 6, 7, 9] |

Answer: [1, 3, 4, 6, 7, 9].

### 6. Run PARTITION on [3, 8, 2, 5, 1, 4, 7, 6]

The pivot is the last element, x = 6, and i starts at 0.

| j | A[j] | Action | Array after |
|---|---|---|---|
| 1 | 3 | 3 ≤ 6, i = 1, swap A[1] with A[1] | [3, 8, 2, 5, 1, 4, 7, 6] |
| 2 | 8 | 8 > 6, nothing | [3, 8, 2, 5, 1, 4, 7, 6] |
| 3 | 2 | 2 ≤ 6, i = 2, swap A[2] with A[3] | [3, 2, 8, 5, 1, 4, 7, 6] |
| 4 | 5 | 5 ≤ 6, i = 3, swap A[3] with A[4] | [3, 2, 5, 8, 1, 4, 7, 6] |
| 5 | 1 | 1 ≤ 6, i = 4, swap A[4] with A[5] | [3, 2, 5, 1, 8, 4, 7, 6] |
| 6 | 4 | 4 ≤ 6, i = 5, swap A[5] with A[6] | [3, 2, 5, 1, 4, 8, 7, 6] |
| 7 | 7 | 7 > 6, nothing | [3, 2, 5, 1, 4, 8, 7, 6] |
| end |  | swap A[6] with A[8] | [3, 2, 5, 1, 4, 6, 7, 8] |

Answer: [3, 2, 5, 1, 4, 6, 7, 8] with q = 6. Everything left of 6 is ≤ 6 and everything right of it is > 6.

### 7. Solve T(n) = 4T(n/2) + n and T(n) = 4T(n/2) + n²

a = 4, b = 2, so c = log₂ 4 = 2 and n^c = n².

T(n) = 4T(n/2) + n: f(n) = n is smaller than n², so n = O(n^(2−ε)) with ε = 1. Case 1, and T(n) = Θ(n²).

T(n) = 4T(n/2) + n²: f(n) = n² = Θ(n²), so this is case 2 and T(n) = Θ(n² log n).

### 8. Why quicksort has no combine step and merge sort has no real divide step

In quicksort the work happens in PARTITION, which is the divide step: it scans the sub-array once, puts the smaller elements on the left, the larger ones on the right, and leaves the pivot in its final place. When the two halves come back sorted, the whole array is sorted, so there is nothing to combine.

In merge sort the divide step is just q = ⌊(p + r)/2⌋, one arithmetic operation that does not look at the values. The work is in MERGE, which walks the two sorted halves once and writes them into a temporary array. That is also why quicksort needs no extra memory and merge sort needs Θ(n).
