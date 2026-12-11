# CS314 — Algorithms tasks 1–4

Youseef Ahmed Abdelhamid Abdelkader
CS314 Analysis of Algorithms

The quizzes, exercises, labs and mini projects from the four lecture decks. One folder per lecture.
Answers are in the `.md` files, the programs are Python 3 and need nothing outside the standard library
except matplotlib for the three that draw a plot.

## Folders

| Folder | What is in it |
|---|---|
| `lecture1-insertion-sort/` | `quiz-answers.md` (exercise 1, MCQs, numerical problem, essay), `insertion_sort_analysis.py` + `report.md` (mini project), `compare_with_merge_sort.py` |
| `lecture2-divide-and-conquer/` | `quiz-answers.md` (MCQs, exercises 5–8), `sorting_lab.py` + `lab-report.md`, `hybrid_sort.py` + `hybrid-sort-report.md` |
| `lecture3-graphs/` | `quiz-answers.md` (MCQs, exercises 5–8), `graph_lab.py` + `lab-report.md`, `word_ladder.py` + `word-ladder-report.md` |
| `lecture4-greedy/` | `quiz-answers.md` (poll and the six worked examples), `optimal_merge.py` + `report.md`, `worked_examples.py` |
| `figures/` | the three plots the measuring programs save |
| `notes.md` | short notes on the decks |

## Running the programs

```bash
python3 lecture1-insertion-sort/insertion_sort_analysis.py
python3 lecture1-insertion-sort/compare_with_merge_sort.py

python3 lecture2-divide-and-conquer/sorting_lab.py
python3 lecture2-divide-and-conquer/hybrid_sort.py

python3 lecture3-graphs/graph_lab.py
python3 lecture3-graphs/word_ladder.py

python3 lecture4-greedy/optimal_merge.py
python3 lecture4-greedy/worked_examples.py
```

Each program prints its results and, for the three measuring ones, saves a plot into `figures/`.
`hybrid_sort.py` takes about 20 seconds because it times twelve cutoffs on 20,000 elements five times each.
