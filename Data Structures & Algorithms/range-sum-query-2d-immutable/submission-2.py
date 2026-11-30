class NumMatrix:
    """
        ##############
        #            #
        #   1##2B    #
        #   #  #     #
        #   3##4D    #
        #   C        #
        #############0

        sumRegion(1, 4) = sum(1, 0) - sum(B, 0) - sum(C, 0) + sum(D, 0)

        preprocessing: O(rows * cols) space and time
        query: O(1) space and time

        .................
        .................
        .................
        .................
        .................
        ...........X#####
        #################
        #################
        #################
    """

    def __init__(self, matrix: List[List[int]]):
        self.rows, self.cols = len(matrix), len(matrix[0])

        # dp[i, j] = sum of all elements in rectangle created by i, j and bottom right corner
        dp = [[0] * (self.cols + 1) for _ in range(self.rows + 1)]

        # O(rows * cols)
        for r in range(self.rows - 1, -1, -1):
            for c in range(self.cols - 1, -1, -1):
                dp[r][c] = dp[r][c+1] + dp[r+1][c] - dp[r+1][c+1] + matrix[r][c]

        self.dp = dp

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        dp = self.dp
        return dp[row1][col1] - dp[row1][col2+1] - dp[row2+1][col1] + dp[row2+1][col2+1]


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)