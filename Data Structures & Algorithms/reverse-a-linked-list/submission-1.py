# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
""" Problem:
- singly linked list
- given a head of linked list
- REVERSE it
- return NEW beginning of the list

Constraints:
* n <= 1000 where n := len(list)
* values are in int range
* no cycles in list

Examples:
# INPUT: [2, 1, 3, 6]
# OUTPUT: [6, 3, 1, 2], and head is node with value 6, not 2

# INPUT: []
# OUTPUT: []

Check list:
* return proper head
* reversed list
* code readablity / variable namings / formatting 
* test cases, edge cases (empty list)
* time and memory complexity

Solution:
solution 1: Iterative with three nodes
* store prev, current and next nodes

* current.next = prev
* prev = current
* current = next
* next = next.next
* (...)
* (...)
* return current when next is None


solution 2: Recursive
2->1->3->6
"""

class Solution:
    def recursive(head):
        if head is None:
            return None

        if head.next is None:
            return head
        
        
        newHead = self.reverseList(head.next)
        head.next.next = head
        head.next = None
        return newHead

    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None:
            return None

        if head.next is None:
            return head
        
        
        newHead = self.reverseList(head.next)
        head.next.next = head
        head.next = None
        return newHead
        # if head is None:
        #     return None
        
        # prev = None
        # current = head
        # next = head.next

        # while next is not None:
        #     current.next = prev

        #     prev = current
        #     current = next
        #     next = next.next

        # current.next = prev
        # return current 

