class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        def idx(c: chr) -> int:
            return ord(c) - ord('a')

        s1_ctr, window_ctr = [0] * 26, [0] * 26
        for i in range(len(s1)):
            s1_ctr[idx(s1[i])] += 1
            window_ctr[idx(s2[i])] += 1

        matches = sum(s1_ctr[i] == window_ctr[i] for i in range(26))

        left = 0
        for r in range(len(s1), len(s2)):
            if matches == 26:
                return True
            
            # add one character to window
            index = idx(s2[r])
            window_ctr[index] += 1

            if window_ctr[index] == s1_ctr[index]:
                matches += 1
            elif window_ctr[index] == s1_ctr[index] + 1:
                matches -= 1

            # remove one character from window
            index = idx(s2[left])
            window_ctr[index] -= 1

            if window_ctr[index] == s1_ctr[index]:
                matches += 1
            elif window_ctr[index] == s1_ctr[index] - 1:
                matches -= 1

            left += 1

        return matches == 26
