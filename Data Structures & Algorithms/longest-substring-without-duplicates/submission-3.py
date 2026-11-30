class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0

        left, right = 0, 0
        lastIndex = {}
        max_length = 1

        for right in range(len(s)):
            if s[right] in lastIndex:
                left = max(left, lastIndex[s[right]] + 1)
                
            lastIndex[s[right]] = right
            length = right - left + 1
            max_length = max(max_length, length)
    
        return max_length            
            
        

