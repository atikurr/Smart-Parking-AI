# ================================
# search_algorithms.py
# BFS, DFS, UCS (GOAL-BASED + COST)
# ================================

from collections import deque
import heapq
from environment import get_neighbors, cell_cost


# ----------------------------
# PATH COST CALCULATION
# ----------------------------
def path_cost(grid, path):
    if not path:
        return float("inf")
    return sum(cell_cost(grid, x, y) for x, y in path)


# ----------------------------
# BFS (GOAL-BASED)
# ----------------------------
def bfs(grid, start, goal):
    queue = deque([(start, [start])])
    visited = set()

    while queue:
        (x, y), path = queue.popleft()

        if (x, y) == goal:
            return path

        visited.add((x, y))

        for nx, ny in get_neighbors(grid, x, y):
            if (nx, ny) not in visited:
                queue.append(((nx, ny), path + [(nx, ny)]))

    return None


# ----------------------------
# DFS (GOAL-BASED)
# ----------------------------
def dfs(grid, start, goal):
    stack = [(start, [start])]
    visited = set()

    while stack:
        (x, y), path = stack.pop()

        if (x, y) == goal:
            return path

        if (x, y) in visited:
            continue

        visited.add((x, y))

        for nx, ny in get_neighbors(grid, x, y):
            stack.append(((nx, ny), path + [(nx, ny)]))

    return None


# ----------------------------
# UCS (GOAL-BASED)
# ----------------------------
def ucs(grid, start, goal):
    pq = [(0, start, [start])]
    visited = set()

    while pq:
        cost, (x, y), path = heapq.heappop(pq)

        if (x, y) == goal:
            return path, cost

        if (x, y) in visited:
            continue

        visited.add((x, y))

        for nx, ny in get_neighbors(grid, x, y):
            new_cost = cost + cell_cost(grid, nx, ny)
            heapq.heappush(
                pq,
                (new_cost, (nx, ny), path + [(nx, ny)])
            )

    return None, float("inf")
