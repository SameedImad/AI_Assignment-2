def heuristic(x1, y1, x2, y2):
    return abs(x1-x2) + abs(y1-y2)

def best_first_search(grid):
    n = len(grid)
    if grid[0][0]==1 or grid[n-1][n-1]==1:
        return -1, None
    visited = [[0]*n for _ in range(n)]
    nodes = [(heuristic(0,0,n-1,n-1),0,0,[(0,0)])]
    moves = [(-1,0),(1,0),(0,-1),(0,1),(-1,-1),(-1,1),(1,-1),(1,1)]
    
    while nodes:
        nodes.sort(key=lambda x: x[0])
        h,x,y,path = nodes.pop(0)
        if (x,y) == (n-1,n-1):
            return len(path), path
        if visited[x][y]:
            continue
        visited[x][y] = 1
        for dx,dy in moves:
            nx,ny = x+dx, y+dy
            if 0<=nx<n and 0<=ny<n and grid[nx][ny]==0 and not visited[nx][ny]:
                nodes.append((heuristic(nx,ny,n-1,n-1),nx,ny,path+[(nx,ny)]))
    return -1, None

def a_star_search(grid):
    n = len(grid)
    if grid[0][0]==1 or grid[n-1][n-1]==1:
        return -1, None
    visited = [[0]*n for _ in range(n)]
    nodes = [(heuristic(0,0,n-1,n-1),0,0,0,[(0,0)])]
    moves = [(-1,0),(1,0),(0,-1),(0,1),(-1,-1),(-1,1),(1,-1),(1,1)]
    
    while nodes:
        nodes.sort(key=lambda x: x[0])
        f,g,x,y,path = nodes.pop(0)
        if (x,y) == (n-1,n-1):
            return len(path), path
        if visited[x][y]:
            continue
        visited[x][y] = 1
        for dx,dy in moves:
            nx,ny = x+dx, y+dy
            if 0<=nx<n and 0<=ny<n and grid[nx][ny]==0 and not visited[nx][ny]:
                ng = g+1
                nf = ng + heuristic(nx,ny,n-1,n-1)
                nodes.append((nf,ng,nx,ny,path+[(nx,ny)]))
    return -1, None

g1 = [[0,1],[1,0]]
g2 = [[0,0,0],[1,1,0],[1,1,0]]
g3 = [[1,0,0],[1,1,0],[1,1,0]]
bl, bp = best_first_search(g1)
# bl, bp = best_first_search(g2)
# bl, bp = best_first_search(g3)

al, ap = a_star_search(g1)
# al, ap = a_star_search(g2)
# al, ap = a_star_search(g3)

print("Grid:", g1)
# print("Grid:", g2)
# print("Grid:", g3)

if bl == -1:
    print("BFS path length:", bl)
else:
    print("BFS path length:", bl, ", path:", bp)
if al == -1:
    print("A* path length:", al)
else:
    print("A* path length:", al, ", path:", ap)
