class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLUMNS = len(board), len(board[0])

        def backtrack(r, c, i) -> bool:
            if i == len(word):
                return True

            if (r < 0 or c < 0 or r >= ROWS or c >= COLUMNS) or \
                board[r][c] != word[i]:
                return False

            board[r][c] = "#" # mark as visited

            res = False
            for dr, dc in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
                res = res or backtrack(r + dr, c + dc, i + 1)
        
            board[r][c] = word[i] # unmark

            return res

        for r in range(ROWS):
            for c in range(COLUMNS):
                if backtrack(r, c, 0):
                    return True
        return False