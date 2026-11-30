# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def listLength(self, head: ListNode | None) -> int:
        length = 0
        while head:
            head = head.next
            length += 1
        return length

    def removeNthFromBeginning(self, head: ListNode | None, n: int) -> ListNode | None:
        if n == 1:
            return head.next
        
        node = head
        for _ in range(n - 2):
            node = node.next
        
        # if not node.next:
            # node.next = None
        # else:
        node.next = node.next.next
        
        return head

    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length = self.listLength(head)
        return self.removeNthFromBeginning(head, length - n + 1)