import time


def _step_cost(grid, cell, wall_values, weight_map):
    val = grid[cell[0]][cell[1]]
    if cell in weight_map:
        return weight_map[cell]
    if val in weight_map:
        return weight_map[val]
    if isinstance(val, (int, float)) and val not in wall_values and val > 1:
        return val
    return 1


def dfs_search(grid, start, goal, wall_values=(1, "#"), weight_map=None):
    start_time = time.perf_counter()
    rows, cols = len(grid), len(grid[0])
    weight_map = weight_map or {}

    stack = [start]
    came_from = {start: None}
    visited = set()
    visited_order = []
    pushed_count = 1
    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    found = False

    while stack:
        current = stack.pop()
        if current in visited:
            continue

        visited.add(current)
        visited_order.append(current)

        if current == goal:
            found = True
            break

        r, c = current
        for dr, dc in reversed(moves):
            nr, nc = r + dr, c + dc
            nxt = (nr, nc)
            if 0 <= nr < rows and 0 <= nc < cols:
                if grid[nr][nc] not in wall_values and nxt not in visited:
                    if nxt not in came_from:
                        came_from[nxt] = current
                    stack.append(nxt)
                    pushed_count += 1

    path = []
    if found:
        node = goal
        while node is not None:
            path.append(node)
            node = came_from[node]
        path.reverse()

    total_cost = sum(_step_cost(grid, cell, wall_values, weight_map) for cell in path[1:]) if len(path) > 1 else 0
    elapsed_ms = (time.perf_counter() - start_time) * 1000

    stats = {
        "algorithm": "DFS",
        "found": found,
        "start": start,
        "goal": goal,
        "path": path,
        "path_steps": max(0, len(path) - 1),
        "visited_order": visited_order,
        "visited_count": len(visited_order),
        "pushed_count": pushed_count,
        "total_cost": total_cost,
        "time_ms": elapsed_ms,
    }
    return path, visited_order, stats