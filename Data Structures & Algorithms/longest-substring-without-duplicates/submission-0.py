class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0

        left, right = 0, 0
        used = set()
        max_length = 1

        while right < len(s):
            while s[right] in used:
                used.remove(s[left])
                left += 1
                
            used.add(s[right])
            max_length = max(max_length, len(used))
            right += 1
    
        return max_length            
            
        

