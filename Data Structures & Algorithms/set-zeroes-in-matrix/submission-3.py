class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        N, M = len(matrix), len(matrix[0])

        def setRow(row: int) -> None:
            for column in range(M):
                matrix[row][column] = 0

        def setColumn(column: int) -> None:
            for row in range(N):
                matrix[row][column] = 0

        rowZero = False

        for i in range(N):
            for j in range(M):
                if matrix[i][j] == 0:
                    matrix[0][j] = 0
                    if i > 0:
                        matrix[i][0] = 0
                    else:
                        rowZero = True

        for i in range(1, N):
            if matrix[i][0] == 0:
                setRow(i)
        
        for j in range(M):
            if matrix[0][j] == 0:
                setColumn(j)

        if rowZero:
            setRow(0)