class Solution:
    def next_position(self, n: int, i: int, j: int):
        """
        # # # # # # #
        # # # # # # #
        # # # # # # #
        # # # # # # #
        # # # # # # #
        # # # # # # #
        # # # # # # #

        (0, 0) -> (0, n - 1)
        (0, 1) -> (1, n - 1)
        (1, 0) -> (0, n - 2)
        (1, 1) -> (1, n - 2)
        
        ???
        (r, c) -> (c, n - 1 - r)
        ???

        (0, n - 1) -> (n - 1, n - 1)
        """
        return j, n - 1 - i
        

    def four_swaps(self, matrix: List[List[int]], i: int, j: int) -> None:
        """
        # # # #
        # # # #
        # # # #
        # # # #
        """
        n = len(matrix)

        x = matrix[i][j]
        for _ in range(4):
            i, j = self.next_position(n, i, j)
            x, matrix[i][j] = matrix[i][j], x
        

    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)

        for i in range(n//2):
            for j in range(i, n - 1 - i):
                self.four_swaps(matrix, i, j)
