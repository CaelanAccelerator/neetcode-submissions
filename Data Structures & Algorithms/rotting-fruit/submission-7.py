class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        dq = deque()
        m,n = len(grid), len(grid[0])
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    dq.append((i,j))
        
        round = 0
        while dq:
            round += 1
            for _ in range(len(dq)):
                i,j = dq.popleft()
                for dx, dy in ((1,0),(-1,0), (0,1), (0,-1)):
                    x, y = i + dx, j + dy
                    if 0 <= x < m and 0 <= y < n and grid[x][y] == 1:
                        grid[x][y] = 2
                        dq.append((x,y))
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    return -1
        return max(round - 1, 0)