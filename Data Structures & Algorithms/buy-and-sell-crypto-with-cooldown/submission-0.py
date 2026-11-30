class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # each day i can either buy, sell or do nothing
        # can only have 0 or 1 neetcoin at once
        # cannot buy the day after sell
        N = len(prices)

        # dp[i][own=0/1][sold=0/1]
        # only vaiable pairs are (own=0, sold=1), (own=1, sold=0), (own=0, sold=0)
        dp = [[[0] * 2 for _ in range(2)] for _ in range(N)]
        
        dp[0][0][0] = 0
        dp[0][1][0] = -prices[0]

        for i in range(1, N):
            dp[i][0][0] = max(dp[i-1][0][0], dp[i-1][0][1])
            dp[i][0][1] = dp[i-1][1][0] + prices[i]
            dp[i][1][0] = max(dp[i-1][1][0], dp[i-1][0][0] - prices[i])

        result = float("-inf")
        for own in range(2):
            for sold in range(2):
                result = max(result, dp[len(prices) - 1][own][sold])

        return result