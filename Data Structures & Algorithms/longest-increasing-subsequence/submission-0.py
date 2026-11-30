from bisect import bisect_left

def binsearch(arr: list[int], x: int) -> int:
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == x:
            return mid
        elif arr[mid] < x:
            left = mid + 1
        else:
            right = mid - 1
        
    return left


class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        if not nums:
            return 0

        # dp[i] - liczba na której kończy się LIS o długości i+1
        # dodatkowo wymagamy, żeby to był najmniejszy LIS, czyli 
        # jeżeli się może kończyć na 2 zamiast 3, to preferujemy taką sytuacje
        # zauwazmy ze dp będzie rosnące
        dp = [nums[0]]
        LIS = 1

        for i in range(1, len(nums)):
            # jezeli to jest najwieksza liczba dotychczas, to przedluz LISa
            if dp[-1] < nums[i]:
                dp.append(nums[i])
                LIS += 1

            # jak nie, to znaczy ze jest liczba od ktorej jest mniejsza
            # mozemy wiec zaaktualizowac LISa w ktoryms miejscu
            # np. [1, 3, 4, 5, 7], num=2
            # ->  [1, 2, 4, 5, 7]
            else:
                # idx = bisect_left(dp, nums[i])
                idx = binsearch(dp, nums[i])
                dp[idx] = nums[i]
        
        return LIS


            