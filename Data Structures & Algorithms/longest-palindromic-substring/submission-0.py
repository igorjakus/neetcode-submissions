class Solution:
    def longestPalindrome(self, s: str) -> str:
        N = len(s)
        max_substr = (0, 0)
        max_length = 1

        for i in range(N):
            # odd lengths
            l, r = i - 1, i + 1
            while l >= 0 and r < N and s[l] == s[r]:
                if r - l + 1 > max_length:
                    max_substr = (l, r)
                    max_length = r - l + 1
                l -= 1
                r += 1

            # even lengths
            l, r = i, i + 1
            while l >= 0 and r < N and s[l] == s[r]:
                if r - l + 1 > max_length:
                    max_substr = (l, r)
                    max_length = r - l + 1
                l -= 1
                r += 1

        l, r = max_substr
        return s[l: r +1]
