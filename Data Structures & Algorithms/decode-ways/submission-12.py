from collections import defaultdict

class Solution:
    def numDecodings(self, s: str) -> int:
        dp = dp2 = 0
        dp1 = 1
    
        for i in range(len(s) - 1, -1, -1):
            dp = 0

            if s[i] != "0":
                dp = dp1

            if i + 1 < len(s) and "10" <= s[i] + s[i + 1] <= "26":
                dp += dp2

            dp1, dp2 = dp, dp1

        return dp1