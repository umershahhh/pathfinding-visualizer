grid = [
  ['S', '.', '.', '#'],
  ['.', '#', '.', '.'],
  ['#', '.', '.', 'E']
]


from collections import deque

def bfs(grid):
  rows = len(grid)
  cols = len(grid[0])

  for i in range(rows):
    for j in range(cols):
      if grid[i][j] == 'S':
        start = (i,j)

  queue = deque([start])
  visited = set()
  visited.add(start)   

  parent = {}

  directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]


  while queue:
    current = queue.popleft()
    x,y = current 

    if grid[x][y] == 'E':
      return reconstruct_path(parent, current)

    for dx, dy in directions:
      nx, ny = x + dx, y + dy

      if 0 <=nx < rows and 0 <= ny < cols:
        if(nx, ny) not in visited and grid[nx][ny] != '#':
          queue.append((nx, ny))
          visited.add((nx, ny))
          parent[(nx, ny)] = (x, y)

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

path = bfs(grid)

if path:
    print("BFS Path found:", path)
else:
    print("BFS No path found")


for (x, y ) in path:
  if grid[x][y] == '.':
    grid[x][y] = '@'

print('BFS grid', grid)