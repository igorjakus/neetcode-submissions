class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        if len(text1) < len(text2):
            text1, text2 = text2, text1

        n, m = len(text1), len(text2)
        prev_lcs = [0] * (m + 1)
        lcs = [0] * (m + 1)

        for i in range(1, n + 1):
            prev_lcs, lcs = lcs, prev_lcs

            for j in range(1, m + 1):
                if text1[i-1] == text2[j-1]:
                    lcs[j] = prev_lcs[j-1] + 1
                else:
                    lcs[j] = max(prev_lcs[j], lcs[j-1])

        return lcs[m]
