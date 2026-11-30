from math import comb

class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        return comb(n - 1 + m - 1, m - 1)