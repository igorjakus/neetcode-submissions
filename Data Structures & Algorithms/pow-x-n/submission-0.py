class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n < 0:
            n *= -1
            x = 1 / x

        result = 1
        base = x

        while n:
            if n & 1:
                result *= base
            base *= base
            n //= 2
        return result