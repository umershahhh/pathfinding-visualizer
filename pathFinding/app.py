
import pygame
import sys
from collections import deque
from heapq import heappush, heappop

pygame.init()

# Constants
WIDTH, HEIGHT = 600, 600
ROWS, COLS = 20, 20
CELL_SIZE = WIDTH // COLS

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 150, 255)
YELLOW = (255, 255, 0)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pathfinding Visualizer")

grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]

mode = "wall"
start = None
end = None


# ---------------- HELPERS ----------------

def reconstruct_path(parent, end):
    path = []
    current = end

    while current in parent:
        path.append(current)
        current = parent[current]

    path.append(current)
    path.reverse()
    return path


def draw_final_path(path):
    if not path:
        print("No path found")
        return

    for (x, y) in path:
        if grid[x][y] != 2 and grid[x][y] != 3:
            grid[x][y] = 4


def clear_path():
    for r in range(ROWS):
        for c in range(COLS):
            if grid[r][c] == 4 or grid[r][c] == 5:
                grid[r][c] = 0


# ---------------- BFS ----------------

def bfs(start, end):
    queue = deque([start])
    visited = set([start])
    parent = {}

    while queue:
        current = queue.popleft()

        if current == end:
            return reconstruct_path(parent, current)

        x, y = current

        for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
            nx, ny = x + dx, y + dy

            if 0 <= nx < ROWS and 0 <= ny < COLS:
                if (nx, ny) not in visited and grid[nx][ny] != 1:
                    queue.append((nx, ny))
                    visited.add((nx, ny))
                    parent[(nx, ny)] = current

    return None


# ---------------- DFS ----------------

def dfs(grid, start, end):
    stack = [start]
    visited = set()
    parent = {}

    while stack:
        current = stack.pop()

        if current == end:
            return reconstruct_path(parent, current)

        if current in visited:
            continue

        visited.add(current)

        x, y = current

        for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
            nx, ny = x + dx, y + dy

            if 0 <= nx < ROWS and 0 <= ny < COLS:
                if (nx, ny) not in visited and grid[nx][ny] != 1:
                    stack.append((nx, ny))
                    parent[(nx, ny)] = current

    return None


# ---------------- A* ----------------

def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def astar(grid, start, end):
    open_list = []
    heappush(open_list, (0, start))

    g_cost = {start: 0}
    parent = {}

    while open_list:
        _, current = heappop(open_list)

        if current == end:
            return reconstruct_path(parent, current)

        x, y = current

        for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
            nx, ny = x + dx, y + dy
            neighbor = (nx, ny)

            if 0 <= nx < ROWS and 0 <= ny < COLS and grid[nx][ny] != 1:

                new_g = g_cost[current] + 1

                if neighbor not in g_cost or new_g < g_cost[neighbor]:
                    g_cost[neighbor] = new_g

                    f = new_g + heuristic(neighbor, end)

                    heappush(open_list, (f, neighbor))
                    parent[neighbor] = current

    return None


# ---------------- DRAW ----------------

def draw_grid():
    for row in range(ROWS):
        for col in range(COLS):
            x = col * CELL_SIZE
            y = row * CELL_SIZE

            color = WHITE

            if grid[row][col] == 1:
                color = BLACK
            elif grid[row][col] == 2:
                color = GREEN
            elif grid[row][col] == 3:
                color = RED
            elif grid[row][col] == 5:
                color = BLUE
            elif grid[row][col] == 4:
                color = YELLOW

            pygame.draw.rect(screen, color, (x, y, CELL_SIZE, CELL_SIZE))
            pygame.draw.rect(screen, GRAY, (x, y, CELL_SIZE, CELL_SIZE), 1)


# ---------------- MAIN LOOP ----------------

while True:
    screen.fill(WHITE)
    draw_grid()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_w:
                mode = "wall"

            elif event.key == pygame.K_s:
                mode = "start"

            elif event.key == pygame.K_e:
                mode = "end"

            elif event.key == pygame.K_b:
                clear_path()
                path = bfs(start, end)
                draw_final_path(path)

            elif event.key == pygame.K_d:
                clear_path()
                path = dfs(grid, start, end)
                draw_final_path(path)

            elif event.key == pygame.K_a:
                clear_path()
                path = astar(grid, start, end)
                draw_final_path(path)

        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = pygame.mouse.get_pos()
            row = pos[1] // CELL_SIZE
            col = pos[0] // CELL_SIZE

            if mode == "wall":
                grid[row][col] = 1

            elif mode == "start":
                if start:
                    grid[start[0]][start[1]] = 0
                start = (row, col)
                grid[row][col] = 2

            elif mode == "end":
                if end:
                    grid[end[0]][end[1]] = 0
                end = (row, col)
                grid[row][col] = 3

    pygame.display.update()