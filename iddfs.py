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


def iddfs_search(grid, start, goal, wall_values=(1, "#"), weight_map=None, max_depth=None):
    start_time = time.perf_counter()
    rows, cols = len(grid), len(grid[0])
    weight_map = weight_map or {}

    if max_depth is None:
        max_depth = rows * cols

    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    total_visited_order = []
    pushed_count = 0
    found = False
    final_came_from = {start: None}

    for limit in range(max_depth + 1):
        stack = [(start, 0)]
        came_from = {start: None}
        best_depth = {start: 0}
        pushed_count += 1

        while stack:
            current, depth = stack.pop()
            total_visited_order.append(current)

            if current == goal:
                found = True
                final_came_from = came_from
                break

            if depth < limit:
                r, c = current
                for dr, dc in reversed(moves):
                    nr, nc = r + dr, c + dc
                    nxt = (nr, nc)
                    if 0 <= nr < rows and 0 <= nc < cols:
                        if grid[nr][nc] not in wall_values:
                            nxt_depth = depth + 1
                            if nxt not in best_depth or nxt_depth < best_depth[nxt]:
                                best_depth[nxt] = nxt_depth
                                came_from[nxt] = current
                                stack.append((nxt, nxt_depth))
                                pushed_count += 1

        if found:
            break

    path = []
    if found:
        node = goal
        while node is not None:
            path.append(node)
            node = final_came_from[node]
        path.reverse()

    total_cost = sum(_step_cost(grid, cell, wall_values, weight_map) for cell in path[1:]) if len(path) > 1 else 0
    elapsed_ms = (time.perf_counter() - start_time) * 1000

    stats = {
        "algorithm": "IDDFS",
        "found": found,
        "start": start,
        "goal": goal,
        "path": path,
        "path_steps": max(0, len(path) - 1),
        "visited_order": total_visited_order,
        "visited_count": len(total_visited_order),
        "pushed_count": pushed_count,
        "total_cost": total_cost,
        "time_ms": elapsed_ms,
    }
    return path, total_visited_order, stats