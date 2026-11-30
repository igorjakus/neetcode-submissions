class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        last_occurence = {}
        for i in range(len(s)):
            last_occurence[s[i]] = i

        res = []
        start = 0
        end = 0
    
        for i in range(len(s)):
            end = max(end, last_occurence[s[i]])
            
            if i == end:
                res.append(end - start + 1)
                start = end + 1

        return res