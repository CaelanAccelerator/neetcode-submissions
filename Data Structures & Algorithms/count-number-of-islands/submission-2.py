class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m,n = len(grid),len(grid[0])
        ans = 0
        def bfs(i,j):
            if grid[i][j] == '0':
                return 0
            dq = deque()
            dq.append((i,j))
            grid[i][j] = '0'
            while dq:
                x, y = dq.popleft()
                for dx, dy in ((1,0), (0,1), (-1, 0), (0, -1)):
                    newx, newy = x + dx, y + dy
                    if 0 <= newx < m and 0 <= newy < n and grid[newx][newy] == '1':
                        grid[newx][newy] = '0'
                        dq.append((newx,newy))
            return 1
        for i in range(m):
            for j in range(n):
                ans += bfs(i,j)

        return ans

