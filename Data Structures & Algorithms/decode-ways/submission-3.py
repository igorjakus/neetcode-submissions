class Solution:
    def numDecodings(self, s: str) -> int:
        dp = [0] * len(s)

        if s[0] != '0':
            dp[0] = 1
        
        if len(s) >= 2 and s[0] != '0' and s[1] != '0':
            dp[1] += 1
    
        if len(s) >= 2 and (s[0] == '1' or (s[0] == '2' and s[1] in '0123456')):
            dp[1] += 1

        for i in range(2, len(s)):
            if s[i] != '0':
                dp[i] += dp[i-1]
            
            if s[i-1] == '1' or (s[i-1] == '2' and s[i] in '0123456'):
                dp[i] += dp[i-2]

        return dp[len(s)-1]