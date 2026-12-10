# AI 8-Puzzle Solver

A Python implementation of three uninformed/informed search strategies for the classic 3×3 sliding-tile puzzle.

## Algorithms
- **Breadth-First Search (BFS):** explores states level by level and finds a shortest solution for unit-cost moves.
- **Depth-First Search (DFS):** explores a branch deeply before backtracking. A depth limit prevents unbounded exploration; DFS does not guarantee the shortest path.
- **A\* Search:** uses `f(n) = g(n) + h(n)` with Manhattan distance as the heuristic. With this heuristic, A* finds an optimal solution for unit-cost moves.

## Requirements
Python 3.9 or newer. No third-party packages are required.

## Run
```bash
python solver.py
```
Enter nine values from 0 to 8. Use `0` for the blank tile, for example:
```text
1 2 3 4 0 6 7 5 8
```

## Notes
The solver validates input and checks puzzle solvability before searching. Search time and number of expanded nodes are displayed. DFS uses a default depth limit of 30.

## Portfolio note
This is a reconstructed educational implementation based on the project description, not a recovered copy of the original coursework.
