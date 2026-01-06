from environment import get_grid
from search_algorithms import bfs, dfs, ucs, path_cost
from visualization import select_start_and_parking, visualize


def main():
    print("\n===== SMART PARKING FINDER =====")

 
    # LEVEL SELECTION
 
    print("\nSelect Difficulty Level:")
    print("1. Easy     (BFS vs DFS)")
    print("2. Medium   (BFS vs DFS vs UCS)")
    print("3. Advanced (Full Comparison)")

    level = input("Enter level (1 / 2 / 3): ").strip()

 
    # LOAD GRID (IMPORTANT)

    grid = get_grid()

   
    # USER SELECT START & PARKING

    print("\nSelect START and PARKING using mouse")
    start, goal = select_start_and_parking(grid)

    print("Start:", start)
    print("Parking:", goal)

   
    # EASY MODE
   
    if level == "1":
        print("\n[ EASY MODE ]")

        bfs_path = bfs(grid, start, goal)
        dfs_path = dfs(grid, start, goal)

        bfs_cost = path_cost(grid, bfs_path)
        dfs_cost = path_cost(grid, dfs_path)

        if bfs_cost <= dfs_cost:
            algo, final_path, cost = "BFS", bfs_path, bfs_cost
        else:
            algo, final_path, cost = "DFS", dfs_path, dfs_cost

    
    # MEDIUM MODE
  
    elif level == "2":
        print("\n[ MEDIUM MODE ]")

        bfs_path = bfs(grid, start, goal)
        dfs_path = dfs(grid, start, goal)
        ucs_path, ucs_cost = ucs(grid, start, goal)

        bfs_cost = path_cost(grid, bfs_path)
        dfs_cost = path_cost(grid, dfs_path)

        candidates = [
            ("BFS", bfs_path, bfs_cost),
            ("DFS", dfs_path, dfs_cost),
            ("UCS", ucs_path, ucs_cost),
        ]

        algo, final_path, cost = min(candidates, key=lambda x: x[2])

  
    # ADVANCED MODE
  
    else:
        print("\n[ ADVANCED MODE ]")

        bfs_path = bfs(grid, start, goal)
        dfs_path = dfs(grid, start, goal)
        ucs_path, ucs_cost = ucs(grid, start, goal)

        bfs_cost = path_cost(grid, bfs_path)
        dfs_cost = path_cost(grid, dfs_path)

        print("\n--- Algorithm Cost Comparison ---")
        print("BFS Cost:", bfs_cost)
        print("DFS Cost:", dfs_cost)
        print("UCS Cost:", ucs_cost)

        candidates = [
            ("BFS", bfs_path, bfs_cost),
            ("DFS", dfs_path, dfs_cost),
            ("UCS", ucs_path, ucs_cost),
        ]

        algo, final_path, cost = min(candidates, key=lambda x: x[2])

        print("\nBest Algorithm Selected:", algo)

  
    # FINAL OUTPUT

    print("\nFinal Algorithm:", algo)
    print("Final Cost:", cost)

    visualize(grid, final_path, goal, algo, cost)


if __name__ == "__main__":
    main()
