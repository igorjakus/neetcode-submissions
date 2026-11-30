class Solution:
    def isHappy(self, n: int) -> bool:
        def sum_of_squares(x: int):
            y = 0
            while x > 0:
                y += (x % 10)*(x%10)
                x //= 10
            return y

        visited = set()

        while n != 1 and n not in visited:
            visited.add(n)
            n = sum_of_squares(n)

        return n == 1

        