AI 8-Puzzle Solver

Project Overview
This project implements three Artificial Intelligence search algorithms to solve the 8-Puzzle problem: Breadth-First Search (BFS), Depth-First Search (DFS), and A* Search.

The program accepts a starting puzzle configuration and finds a path to the goal state.

 Technologies Used
- Python 3.9+
- Artificial Intelligence
- Search Algorithms

Algorithms Implemented
1. **Breadth-First Search (BFS):** Explores states level by level and finds a shortest solution.
2. **Depth-First Search (DFS):** Explores deeper states before backtracking.
3. **A* Search:** Uses a heuristic to guide the search towards the goal state.

 How to Run
1. Install Python.
2. Download or clone this repository.
3. Open the project folder in a terminal.
4. Run:

```bash
py solver.py
```

5. Enter nine numbers from 0 to 8, separated by spaces. Use 0 for the blank tile.
6. Choose an algorithm:
   - 1 for BFS
   - 2 for DFS
   - 3 for A*

Testing Results

All three algorithms successfully solved the same test puzzle.

| Measurement | BFS | DFS | A* |
|---|---:|---:|---:|
| Nodes explored | 9 | 146,500 | 3 |
| Execution time | 0.000831 s | 0.537413 s | 0.000331 s |
| Solution depth | 2 moves | 30 moves | 2 moves |
| Status | Passed | Passed | Passed |

Testing Conclusion
For the tested puzzle, A* explored the fewest nodes and had the lowest recorded execution time. BFS also found a shortest solution, while DFS found a valid but longer solution.

These results are from one test case and may vary across different puzzles and computers.

See [TESTING.md](TESTING.md) for the detailed testing report.

 Portfolio Note
This project is a portfolio version developed to demonstrate the concepts, technical skills and functionality of the original academic project. It highlights my practical application of Computer Science knowledge and problem-solving skills.
