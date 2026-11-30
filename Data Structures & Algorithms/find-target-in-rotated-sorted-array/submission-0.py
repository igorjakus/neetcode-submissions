class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # do 3 binsearches
        # 1st – find boundary between two sorted parts
        # 2nd – look at left part
        # 3rd – look at right part

        def binsearch_find(left: int, right: int) -> int:
            while left <= right:
                mid = (left + right) // 2

                if nums[mid] < target:
                    left = mid + 1
                elif nums[mid] > target:
                    right = mid - 1
                else:
                    return mid
            
            return -1

        def binsearch_find_partition() -> int:
            left = 0
            right = len(nums) - 1

            # 3 4 5 6 1 2

            while left <= right:
                mid = (left + right) // 2
    
                if right - left <= 1:
                    return left if nums[left] < nums[right] else right
                elif nums[left] < nums[mid]:
                    left = mid
                elif nums[mid] < nums[left]:
                    right = mid

            raise RuntimeError

        # find the point of partition
        p = binsearch_find_partition()
        if p == -1:
            raise RuntimeError

        i = binsearch_find(0, p - 1)
        j = binsearch_find(p, len(nums) - 1)
    
        if i != -1:
            return i
        if j != -1:
            return j
        else:
            return -1
        