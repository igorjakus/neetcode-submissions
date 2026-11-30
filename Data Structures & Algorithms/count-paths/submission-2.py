class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        n, m = sorted([n, m])
        # (min x max) matrix

        dp = [1] * n 

        for i in range(1, m):
            for j in range(1, n):
                dp[j] = dp[j] + dp[j - 1] 
        
        return dp[n - 1]
        