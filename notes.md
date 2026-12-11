# 5  Notes

- Lecture 4 has no knowledge-check slide in its deck, so task 4.1 is the poll on slide 101 and the six worked examples are recomputed in table 4.1.
- In the lecture 2 lab, quicksort on sorted and reversed input is quadratic with the last-element pivot, so those two columns stop at n = 4,000 instead of 10⁶; the extrapolation is about 13 hours. Random input was measured to n = 32,000.
- In the lecture 3 lab the recursive DFS stops at V = 20,000 because Python's recursion limit is reached; BFS and the explicit-stack DFS were measured to V = 100,000.
- The Word Ladder ladder is one step shorter than the deck's example because my word list also contains “cot”. With the deck's six words the program gives the deck's ladder.
- The mini projects are one per lecture, chosen from the deck's own project lists: slide 42 for lecture 1, slide 97 for lecture 2, slide 81 for lecture 3 and slide 60 for lecture 4.
- All timings are from one machine with Python 3, median of three to five runs. The comparison and shift counts are exact and do not depend on the machine.
