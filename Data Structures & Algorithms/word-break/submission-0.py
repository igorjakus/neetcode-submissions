from functools import cache

class Solution:
    
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        @cache
        def rec(s: str):
            if not s:
                return False
            
            if s in wordDict:
                return True
            
            for i in range(len(s)):
                left_s = s[:i]
                right_s = s[i:]
                if rec(left_s) and rec(right_s):
                    return True

            return False

        return rec(s)
