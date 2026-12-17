class Solution {
public:
    bool isValidSudoku(vector<vector<char>>& board) {
        vector<vector<int>> rowSet(9, {0,0,0,0,0,0,0,0,0});
        vector<vector<int>> colSet(9, {0,0,0,0,0,0,0,0,0});
        vector<vector<int>> gridSet(9, {0,0,0,0,0,0,0,0,0});
        for (int i = 0; i < 9; i++) {
            for (int j = 0; j < 9; j++) {
                if(board[i][j] == '.') continue;
                int num = board[i][j] - '1';
                if(rowSet[i][num] > 0){
                    return false;
                }
                rowSet[i][num]++;
                if(colSet[j][num] > 0){
                    return false;
                }
                colSet[j][num]++;
                if (gridSet[(i/3) * 3 + (j/3)][num] > 0) {
                    return false;
                }
                gridSet[(i/3) * 3 + (j/3)][num]++;
            }
        }
        return true;
    }
};
