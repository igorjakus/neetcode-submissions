class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLUMNS = len(board), len(board[0])

        def suffix(r, c, i) -> bool:
            if i == len(word):
                return True

            if (r < 0 or c < 0 or r >= ROWS or c >= COLUMNS) or \
                board[r][c] != word[i]:
                return False

            board[r][c] = "#" # mark as visited

            res = suffix(r + 1, c, i + 1) or \
                  suffix(r - 1, c, i + 1) or \
                  suffix(r, c + 1, i + 1) or \
                  suffix(r, c - 1, i + 1)
        
            board[r][c] = word[i] # unmark

            return res

        for r in range(ROWS):
            for c in range(COLUMNS):
                if suffix(r, c, 0):
                    return True
        return False