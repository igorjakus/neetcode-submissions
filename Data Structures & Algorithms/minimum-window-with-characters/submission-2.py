from collections import Counter, defaultdict

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        best_length = float("inf")
        best_l, best_r = None, None

        letters_to_solve = len(t)
        counter_t = Counter(t)

        counter = defaultdict(int)
        l = 0

        for r in range(len(s)):
            c = s[r]
            counter[c] += 1
            if counter[c] <= counter_t[c]:
                letters_to_solve -= 1

            while l <= r and letters_to_solve == 0:
                length = r - l + 1
                if length < best_length:
                    best_length = length
                    best_l = l
                    best_r = r

                c = s[l]
                counter[c] -= 1
                if counter[c] < counter_t[c]:
                    letters_to_solve += 1
                l += 1

        return "" if best_length == float("inf") else s[best_l:best_r+1]
