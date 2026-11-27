import tkinter as tk
from astar import astar_search
from bfs import bfs_search
from dfs import dfs_search
from greedy import greedy_best_first_search
from gui import MazeAlgorithmsGUI
from iddfs import iddfs_search
from ucs import ucs_search


def main():
    maze = [
        [0, 0, 0, 1, 0, 0, 0, 0],
        [0, 1, 0, 1, 0, 1, 1, 0],
        [0, 1, 0, 0, 0, 0, 1, 0],
        [0, 0, 1, 1, 1, 0, 0, 0],
        [1, 0, 0, 0, 1, 1, 1, 0],
        [1, 1, 1, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 1, 1, 0, 1],
        [0, 1, 1, 0, 0, 0, 0, 0],
    ]

    start = (0, 0)
    goal = (7, 7)

    algorithms = {
        "BFS": bfs_search,
        "DFS": dfs_search,
        "UCS": ucs_search,
        "IDDFS": iddfs_search,
        "Greedy": greedy_best_first_search,
        "A*": astar_search,
    }

    root = tk.Tk()
    MazeAlgorithmsGUI(
        root=root,
        grid=maze,
        start=start,
        goal=goal,
        algorithms=algorithms,
    )
    root.mainloop()


if __name__ == "__main__":
    main()