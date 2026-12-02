# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow, fast = head, head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

            if slow == fast:
                return True
        return False


"""
K steps to enter cycle
L steps full cycle

0th step:
slow = 0
fast = 1

1st step:
slow = 1
fast = 3

ith step:
slow = i
fast = 2i + 1

k+i step:
slow = i+k
fast = 2(i+k)+1=2i+2k+1

i+k = 2i + 2k + 1 mod L
i + k + 1 = 0 mod L
i + k + 1 = mL


L = 5
K = 10
10 + 1 + i = 5m
i = 4
"""
