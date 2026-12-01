class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        n = len(blocks)
        best = k

        for i in range(n - k + 1):
            s = 0
            for j in range(i, i + k):
                if blocks[j] == "B":
                    s += 1
            best = min(best, k - s)
        return best
