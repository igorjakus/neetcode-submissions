class Solution:
    def numDecodings(self, s: str) -> int:
        if s and s[0] == '0':
            return 0

        if len(s) <= 1:
            return 1
        
        result = self.numDecodings(s[1:])

        if int(s[:2]) < 27:
            result += self.numDecodings(s[2:])
        
        return result