# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        def split(root: ListNode) -> ListNode:
            if root is None:
                raise ValueError("Can't split empty list! (passed None)")

            slow, fast = root, root.next

            while fast is not None and fast.next is not None:
                slow = slow.next
                fast = fast.next.next
            
            first_half = root
            second_half = slow.next
            slow.next = None
            return first_half, second_half
    
        def reverse(root: ListNode) -> ListNode:
            cur = root
            prev = None

            while cur is not None:
                tmp = cur.next
                cur.next = prev
                prev, cur = cur, tmp

            return prev
        
        def merge(left: ListNode, right: ListNode) -> ListNode:
            if left is None:
                return right
            if right is None:
                return left

            root = left        

            while right:
                left_next = left.next
                right_next = right.next
    
                left.next = right
                right.next = left_next
                
                left = left_next
                right = right_next

            return root

        ls, rs = split(head)
        rs = reverse(rs)
        result = merge(ls, rs)
