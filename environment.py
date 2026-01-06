# ================================
# environment.py
# ADVANCED & SCALABLE ENVIRONMENT
# ================================

"""
Legend:
. = Normal road
T = Traffic (high cost)
W = Water / bad road
H = Highway (low cost)
X = Blocked
P = Parking spot
"""


# GRID FACTORY (returns a fresh grid every time)

def get_grid():
    return [
        ['.', 'W', 'T', 'X', 'H', '.', '.', 'X', 'P', '.'],
        ['.', 'X', 'T', 'P', 'H', 'X', '.', 'X', 'W', '.'],
        ['.', '.', 'X', '.', 'T', '.', '.', '.', 'P', '.'],
        ['H', 'H', 'W', '.', '.', 'X', 'H', '.', '.', '.'],
        ['.', 'H', '.', '.', 'T', '.', 'H', 'X', 'P', '.'],
        ['.', 'X', 'H', 'X', '.', 'W', '.', '.', '.', '.'],
        ['.', '.', '.', 'X', '.', 'X', 'H', 'H', '.', '.'],
        ['X', 'T', '.', '.', 'W', '.', 'X', '.', 'T', '.'],
        ['.', '.', 'H', 'X', 'T', '.', '.', '.', '.', '.'],
        ['.', 'X', '.', '.', '.', 'H', 'X', 'T', '.', 'P']
    ]




# MOVEMENT DIRECTIONS (4-way)

DIRECTIONS = [
    (0, 1),   # right
    (1, 0),   # down
    (0, -1),  # left
    (-1, 0)   # up
]



# NEIGHBOR FUNCTION

def get_neighbors(grid, x, y):
    """
    Returns all valid neighbors (not blocked)
    """
    neighbors = []

    for dx, dy in DIRECTIONS:
        nx, ny = x + dx, y + dy

        if 0 <= nx < len(grid) and 0 <= ny < len(grid[0]):
            if grid[nx][ny] != 'X':   # only X is blocked
                neighbors.append((nx, ny))

    return neighbors



# COST FUNCTION (VERY IMPORTANT FOR UCS / A*)

def cell_cost(grid, x, y):
    """
    Movement cost based on road type
    """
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



# HELPER: FIND ALL PARKING SPOTS

def get_all_parkings(grid):
    """
    Returns list of all parking coordinates
    """
    parkings = []

    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == 'P':
                parkings.append((i, j))

    return parkings



# DEBUG / TEST

if __name__ == "__main__":
    grid = get_grid()

    print("Advanced City Grid:")
    for row in grid:
        print(row)

    print("\nParking Locations:")
    for p in get_all_parkings(grid):
        print("Parking at:", p)

    print("\nCost Test:")
    print("Normal:", cell_cost(grid, 0, 0))
    print("Traffic:", cell_cost(grid, 0, 2))
    print("Highway:", cell_cost(grid, 0, 4))
