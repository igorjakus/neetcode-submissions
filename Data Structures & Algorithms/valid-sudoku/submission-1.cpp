class Solution {
public:
    bool isValidSudoku(vector<vector<char>>& board) {
        unordered_set<char> placed;
        for(int r = 0; r < 9; r++) {
            for(int c = 0; c < 9; c++) {
                char cell = board[r][c];
                if(cell == '.') continue;
                if(placed.find(cell) != placed.end()) return false;
                placed.insert(cell);
            }
            placed.clear();
        }
        
        for(int c = 0; c < 9; c++) {
            for(int r = 0; r < 9; r++) {
                char cell = board[r][c];
                if(cell == '.') continue;
                if(placed.find(cell) != placed.end()) return false;
                placed.insert(cell);
            }
            placed.clear();
        }

        for(int x = 0; x < 3; x++) {
            for(int y = 0; y < 3; y++) {
                placed.clear();
                for(int r = 0; r < 3; r++) {
                    for(int c = 0; c < 3; c++) {
                        char cell = board[3 * y + r][3 * x + c];        
                        if(cell == '.') continue;
                        if(placed.find(cell) != placed.end()) return false;
                        placed.insert(cell);
                    }
                }
            }
        }
        
        return true;
    }
};