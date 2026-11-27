# AI Maze Solver 🧩

A grid-based pathfinding project in Python built to test and compare classical and heuristic search algorithms from a start cell (`S`) to a goal cell (`G`), complete with an interactive Tkinter visualizer and run metrics.

## Algorithms

- **BFS** (`bfs.py`) — Level-by-level traversal with a FIFO queue.
- **DFS** (`dfs.py`) — Deep branch exploration with a LIFO stack.
- **UCS** (`ucs.py`) — Lowest cumulative path cost first via priority queue.
- **IDDFS** (`iddfs.py`) — Iterative depth-limited DFS across increasing depth bounds.
- **Greedy** (`greedy.py`) — Best-first search guided by Manhattan distance $h(n)$.
- **A\*** (`astar.py`) — Heuristic search combining path cost and Manhattan distance via $f(n) = g(n) + h(n)$.

## Project Structure

- `bfs.py`, `dfs.py`, `ucs.py`, `iddfs.py`, `greedy.py`, `astar.py` — Search implementations.
- `gui.py` — Grid visualization and step/path animation.
- `main.py` — Entry point wiring the maze setup, algorithms, and GUI.

## Team

Sohaila Kareem, Ruqaya, Amal, Ruqaya Ahmed, Reem Mostafa, and Shahd Gamal[cite: 5].
