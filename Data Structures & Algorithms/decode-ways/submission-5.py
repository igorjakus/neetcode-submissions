class Solution:
    def numDecodings(self, s: str) -> int:
        if s[0] == '0':
            return 0
        
        elif len(s) == 1:
            return 1

        
        dp_penult = s[0] != '0'
        dp_prev = (
            (dp_penult if s[1] != '0' else 0) + 
            (s[0] == '1' or (s[0] == '2' and s[1] in '0123456'))
        )

        for i in range(2, len(s)):
            dp = 0
            if s[i] != '0':
                dp += dp_prev
            
            if s[i-1] == '1' or (s[i-1] == '2' and s[i] in '0123456'):
                dp += dp_penult

            dp_penult, dp_prev = dp_prev, dp

        return dp_prev