import heapq

def a_star(grid, start, goal):
    rows, cols = len(grid), len(grid[0])
    open_set = []
    heapq.heappush(open_set, (0, start))
    came_from = {}
    g_score = {start: 0}
    f_score = {start: abs(start[0]-goal[0]) + abs(start[1]-goal[1])}

    while open_set:
        current = heapq.heappop(open_set)[1]
        if current == goal:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            return path[::-1]

        for dx, dy in [(0,1), (0,-1), (1,0), (-1,0)]:
            neighbor = (current[0] + dx, current[1] + dy)
            if 0 <= neighbor[0] < rows and 0 <= neighbor[1] < cols and grid[neighbor[0]][neighbor[1]] == 0:
                tentative_g = g_score[current] + 1
                if tentative_g < g_score.get(neighbor, float('inf')):
                    came_from[neighbor] = current
                    g_score[neighbor] = tentative_g
                    f_score[neighbor] = tentative_g + abs(neighbor[0]-goal[0]) + abs(neighbor[1]-goal[1])
                    heapq.heappush(open_set, (f_score[neighbor], neighbor))
    return "No Path"

# EXAMPLE 1: Avoiding a Simple Wall
grid1 = [[0, 0, 0], [1, 1, 0], [0, 0, 0]]
print(f"Example 1 (Wall) Path: {a_star(grid1, (0,0), (2,0))}")

# EXAMPLE 2: Navigating a Long Corridor
grid2 = [[0, 1, 0, 0], [0, 1, 0, 1], [0, 0, 0, 1]]
print(f"Example 2 (Corridor) Path: {a_star(grid2, (0,0), (0,3))}")