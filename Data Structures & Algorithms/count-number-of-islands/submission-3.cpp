class Solution {
public:
    int numIslands(vector<vector<char>>& grid) {
        queue<pair<int,int>> q;
        int directions[4][2] = {{1,0}, {0,1}, {-1,0}, {0,-1}};

        int m = grid.size();
        int n = grid[0].size();
        int ans = 0;
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                if (grid[i][j] == '0') continue;
                ans += 1;
                q.push({i,j});
                while(!q.empty()){
                    auto cur = q.front();
                    q.pop();
                    for (int k = 0; k < 4; k++){
                        int x = cur.first + directions[k][0];
                        int y = cur.second + directions[k][1];
                        if(x < 0 || x >= m || y < 0 || y >= n || grid[x][y] == '0') continue;
                        grid[x][y] = '0';
                        q.push({x,y});
                    }
                }
            }
        }
        return ans;
    }
};
