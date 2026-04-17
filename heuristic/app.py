grid = [
  ['S', '.', '.', '#'],
  ['.', '#', '.', '.'],
  ['#', '.', '.', 'E']
]



from heapq import heappush, heappop

def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def astar(grid):
    rows = len(grid)
    cols = len(grid[0])

    # Find start and end
    for i in range(rows):
        for j in range(cols):
            if grid[i][j] == 'S':
                start = (i, j)
            if grid[i][j] == 'E':
                end = (i, j)

    open_list = []
    heappush(open_list, (0, start))

    g_cost = {start: 0}
    parent = {}

    directions = [(-1,0), (1,0), (0,-1), (0,1)]

    while open_list:
        _, current = heappop(open_list)

        if current == end:
            return reconstruct_path(parent, current)

        x, y = current

        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            neighbor = (nx, ny)

            if 0 <= nx < rows and 0 <= ny < cols and grid[nx][ny] != '#':

                new_g = g_cost[current] + 1

                if neighbor not in g_cost or new_g < g_cost[neighbor]:
                    g_cost[neighbor] = new_g

                    f = new_g + heuristic(neighbor, end)

                    heappush(open_list, (f, neighbor))
                    parent[neighbor] = current

    return None


def reconstruct_path(parent, end):
    path = []
    current = end

    while current in parent:
        path.append(current)
        current = parent[current]

    path.append(current)  # add start
    path.reverse()
    return path


path = astar(grid)

if path:
    print("A* Path found:", path)
else:
    print("No path found")


# Print grid with path
if path:
    for (x, y) in path:
        if grid[x][y] == '.':
            grid[x][y] = '$'

    for row in grid:
        print(' '.join(row))
