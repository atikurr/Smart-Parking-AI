# ================================
# environment.py
# ADVANCED & SCALABLE ENVIRONMENT
# ================================

import random

"""
Legend:
. = Normal road
T = Traffic (high cost)
W = Water / bad road
H = Highway (low cost)
X = Blocked
P = Parking spot
"""

# -------------------------------
# RANDOM GRID GENERATOR
# -------------------------------
def generate_random_grid(
    rows=10,
    cols=10,
    parking_count=3,
    block_ratio=0.15,
    traffic_ratio=0.15,
    highway_ratio=0.10,
    water_ratio=0.10
):
    grid = [['.' for _ in range(cols)] for _ in range(rows)]

    for i in range(rows):
        for j in range(cols):
            r = random.random()

            if r < block_ratio:
                grid[i][j] = 'X'
            elif r < block_ratio + traffic_ratio:
                grid[i][j] = 'T'
            elif r < block_ratio + traffic_ratio + highway_ratio:
                grid[i][j] = 'H'
            elif r < block_ratio + traffic_ratio + highway_ratio + water_ratio:
                grid[i][j] = 'W'

    # Place parking spots
    placed = 0
    while placed < parking_count:
        x = random.randint(0, rows - 1)
        y = random.randint(0, cols - 1)
        if grid[x][y] == '.':
            grid[x][y] = 'P'
            placed += 1

    return grid


# -------------------------------
# LEVEL-BASED GRID FACTORY ✅
# -------------------------------
def get_grid_by_level(level):
    if level == "1":      # EASY
        return generate_random_grid(
            block_ratio=0.05,
            traffic_ratio=0.05,
            highway_ratio=0.15,
            water_ratio=0.05,
            parking_count=2
        )

    elif level == "2":    # MEDIUM
        return generate_random_grid(
            block_ratio=0.12,
            traffic_ratio=0.15,
            highway_ratio=0.12,
            water_ratio=0.10,
            parking_count=3
        )

    else:                 # ADVANCED
        return generate_random_grid(
            block_ratio=0.20,
            traffic_ratio=0.20,
            highway_ratio=0.10,
            water_ratio=0.15,
            parking_count=5
        )


# -------------------------------
# MOVEMENT DIRECTIONS
# -------------------------------
DIRECTIONS = [
    (0, 1),   # right
    (1, 0),   # down
    (0, -1),  # left
    (-1, 0)   # up
]


def get_neighbors(grid, x, y):
    neighbors = []
    for dx, dy in DIRECTIONS:
        nx, ny = x + dx, y + dy
        if 0 <= nx < len(grid) and 0 <= ny < len(grid[0]):
            if grid[nx][ny] != 'X':
                neighbors.append((nx, ny))
    return neighbors


# -------------------------------
# COST FUNCTION
# -------------------------------
def cell_cost(grid, x, y):
    cell = grid[x][y]

    if cell == 'T':
        return 6
    elif cell == 'W':
        return 4
    elif cell == 'H':
        return 1
    elif cell == 'P':
        return 3
    else:
        return 2


# -------------------------------
# DEBUG
# -------------------------------
if __name__ == "__main__":
    g = get_grid_by_level("3")
    print("Generated Grid:")
    for r in g:
        print(r)
