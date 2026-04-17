grid = [
  ['S', '.', '.', '#'],
  ['.', '#', '.', '.'],
  ['#', '.', '.', 'E']
]



def dfs(grid):
  rows = len(grid)
  cols = len(grid[0])

  for i in range(rows):
    for j in range(cols):
      if grid[i][j] == 'S':
        start = (i,j)

  stack = [start]
  visited = set()
  visited.add(start)   

  parent = {}

  directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]


  while stack:
    current = stack.pop()
    x,y = current 

    if grid[x][y] == 'E':
      return reconstruct_path(parent, current)

    for dx, dy in directions:
      nx, ny = x + dx, y + dy

      if 0 <=nx < rows and 0 <= ny < cols:
        if(nx, ny) not in visited and grid[nx][ny] != '#':
          stack.append((nx, ny))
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

path = dfs(grid)

if path:
    print("DFS Path found:", path)
else:
    print("DFS No path found")




for (x, y ) in path:
  if grid[x][y] == '.':
    grid[x][y] = '+'
    print('DFS', grid)
