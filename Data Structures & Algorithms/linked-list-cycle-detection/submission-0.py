# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

""" Problem:
- given head
- true <=> there is cycle
- false <=> there is no cycle
- cycle is if we can visit node again by following next pointer
- cycle is when we can **revisit** node

Constraints:
* 1 <= n <= 1000 (n := len(list))
* -1000 <= values <= 1000

Checklist:
[*] returns bool
[*] no infinite loop
[*] edge cases (single node with / without cycle, many cycles?)
[*] test cases
[*] code readability / variable names / formatting
[*] code complexity (both time and memory) -> O(n) time, O(n) memory

Solutions:
solution 1:
* store visited nodes in unordered set 
* transverse linked list
* if we found None then false
* if we found visited then true
* since we have finite number of nodes it has to stop somewhen

solution 2 (unique values):
* if we have unique values then we can **improve** solution 1
* we can use bool array instead of unordered set to store visited


"""

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        visited = set()
        while head:
            if head in visited:
                return True

            visited.add(head)
            head = head.next
        return False
        