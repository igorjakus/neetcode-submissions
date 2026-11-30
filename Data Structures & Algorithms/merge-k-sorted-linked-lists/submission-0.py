# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
import heapq

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        result = ListNode(0)
        current = result
        heap = []

        for i, node in enumerate(lists):
            if node is not None:
                heapq.heappush(heap, (node.val, i))

        while heap:
            _, index = heapq.heappop(heap)
            current.next = lists[index]

            current = current.next
            lists[index] = lists[index].next
            
            if lists[index] is not None:
                heapq.heappush(heap, (lists[index].val, index))

        return result.next
