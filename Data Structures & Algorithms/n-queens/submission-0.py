class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        solutions = []

        rows_taken = [False] * n
        # diag_taken = [False] * ???
        solution = []

        def backtrack(col: int):
            if col == n:
                solutions.append(solution[:])
                return

            for row in range(n):
                if not rows_taken[row] and free_diagonal(row, col, solution):
                    solution.append(row)
                    rows_taken[row] = True
                    backtrack(col + 1)
                    solution.pop()
                    rows_taken[row] = False

        def free_diagonal(row, col, solution):
            r, c = row - 1, col - 1
            while c >= 0 and r >= 0:
                if solution[c] == r:
                    return False
                r, c = r - 1, c - 1

            r, c = row + 1, col - 1
            while c >= 0 and r < n:
                if solution[c] == r:
                    return False
                r, c = r + 1, c - 1

            return True

        backtrack(0)

        # format answer
        answer = []
        for solution in solutions:
            solution_str = []
            for col in solution:
                s = "." * col + "Q" + (n - 1 - col) * "."
                solution_str.append(s)
            answer.append(solution_str)

        return answer
