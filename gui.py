import tkinter as tk
from tkinter import ttk


class MazeAlgorithmsGUI:
    def __init__(self, root, grid, start, goal, algorithms, wall_values=(1, "#"), weight_map=None):
        self.root = root
        self.root.title("AI Maze Solver - 6 Search Algorithms")
        self.grid = grid
        self.start = start
        self.goal = goal
        self.algorithms = algorithms
        self.wall_values = wall_values
        self.weight_map = weight_map or {}

        self.rows = len(grid)
        self.cols = len(grid[0])
        self.cell_size = 38
        self.after_id = None

        top_bar = tk.Frame(root)
        top_bar.pack(pady=(10, 4))

        tk.Label(top_bar, text="Algorithm:", font=("Segoe UI", 10, "bold")).pack(side=tk.LEFT, padx=(0, 6))
        self.algo_var = tk.StringVar(value=list(algorithms.keys())[0])
        self.algo_menu = ttk.Combobox(
            top_bar,
            textvariable=self.algo_var,
            values=list(algorithms.keys()),
            state="readonly",
            width=16,
            font=("Segoe UI", 10),
        )
        self.algo_menu.pack(side=tk.LEFT, padx=4)

        tk.Button(
            top_bar,
            text="Run Search",
            command=self.run_search,
            font=("Segoe UI", 10, "bold"),
        ).pack(side=tk.LEFT, padx=6)

        tk.Button(
            top_bar,
            text="Reset",
            command=self.reset_grid,
            font=("Segoe UI", 10),
        ).pack(side=tk.LEFT, padx=4)

        self.canvas = tk.Canvas(
            root,
            width=self.cols * self.cell_size,
            height=self.rows * self.cell_size,
            bg="white",
        )
        self.canvas.pack(padx=12, pady=8)

        self.status_label = tk.Label(
            root,
            text="Select an algorithm and press 'Run Search'",
            font=("Segoe UI", 9),
            wraplength=self.cols * self.cell_size + 20,
        )
        self.status_label.pack(pady=(0, 10))

        self.rects = {}
        self.draw_grid()

    def cancel_animation(self):
        if self.after_id is not None:
            self.root.after_cancel(self.after_id)
            self.after_id = None

    def cell_color(self, r, c):
        pos = (r, c)
        if pos == self.start:
            return "#2ecc71"
        if pos == self.goal:
            return "#e74c3c"
        if self.grid[r][c] in self.wall_values:
            return "#1e293b"
        if pos in self.weight_map or (isinstance(self.grid[r][c], (int, float)) and self.grid[r][c] > 1):
            return "#f59e0b"
        return "#ffffff"

    def draw_grid(self):
        self.canvas.delete("all")
        self.rects.clear()
        for r in range(self.rows):
            for c in range(self.cols):
                x1 = c * self.cell_size
                y1 = r * self.cell_size
                x2 = x1 + self.cell_size
                y2 = y1 + self.cell_size
                rect = self.canvas.create_rectangle(
                    x1, y1, x2, y2, fill=self.cell_color(r, c), outline="#cbd5e1"
                )
                self.rects[(r, c)] = rect

                if (r, c) == self.start:
                    self.canvas.create_text((x1 + x2) / 2, (y1 + y2) / 2, text="S", fill="white", font=("Segoe UI", 11, "bold"))
                elif (r, c) == self.goal:
                    self.canvas.create_text((x1 + x2) / 2, (y1 + y2) / 2, text="G", fill="white", font=("Segoe UI", 11, "bold"))

    def reset_grid(self):
        self.cancel_animation()
        self.draw_grid()
        self.status_label.config(text="Select an algorithm and press 'Run Search'")

    def paint_cell(self, pos, color):
        rect = self.rects.get(pos)
        if rect and pos != self.start and pos != self.goal:
            self.canvas.itemconfig(rect, fill=color)

    def run_search(self):
        self.cancel_animation()
        self.draw_grid()

        algo_name = self.algo_var.get()
        solve_func = self.algorithms[algo_name]
        path, visited_order, stats = solve_func(
            self.grid, self.start, self.goal, self.wall_values, self.weight_map
        )

        visited_steps = [p for p in visited_order if p != self.start and p != self.goal]
        path_steps = [p for p in (path or []) if p != self.start and p != self.goal]

        def animate_visited(idx=0):
            if idx < len(visited_steps):
                self.paint_cell(visited_steps[idx], "#93c5fd")
                self.after_id = self.root.after(45, lambda: animate_visited(idx + 1))
            else:
                animate_path(0)

        def animate_path(idx=0):
            if idx < len(path_steps):
                self.paint_cell(path_steps[idx], "#a855f7")
                self.after_id = self.root.after(75, lambda: animate_path(idx + 1))
            else:
                self.after_id = None
                found_text = "Found" if stats.get("found") else "Not Found"
                self.status_label.config(
                    text=(
                        f"[{algo_name}] {found_text} | Visited: {stats.get('visited_count', len(visited_order))} "
                        f"| Steps: {stats.get('path_steps', max(0, len(path) - 1))} "
                        f"| Cost: {stats.get('total_cost', 0)} | Pushed: {stats.get('pushed_count', 0)} "
                        f"| Time: {stats.get('time_ms', 0.0):.2f} ms"
                    )
                )

        animate_visited()