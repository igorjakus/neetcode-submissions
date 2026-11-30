"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def index_to_random(self, head: 'Optional[Node]') -> dict[int, int]:
        """For each node in list, point it's index to index of node it has random pointer to"""
        indices = {}  # node -> index
        random = {} # index -> node
        current, i = head, 0
        while current is not None:
            indices[current] = i
            random[i] = current.random
        
            current = current.next
            i += 1

        index_to_random = {} # index -> index, which node points to what node index-wise
        for j in range(i):
            if random[j] is None:
                index_to_random[j] = -1
            else:
                index_to_random[j] = indices[random[j]]
        
        return index_to_random

    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        random_pointers = self.index_to_random(head)

        root = Node(0)
        nodes = {-1: None} # index -> node

        i = 0         
        copy = root
        current = head
        while current is not None:
            val = current.val
            copy.next = Node(val)

            copy = copy.next
            current = current.next
            nodes[i] = copy
            
            i += 1
            
        i = 0         
        copy = root.next
        while copy is not None:
            index_it_points = random_pointers[i]
            copy.random = nodes[index_it_points]

            copy = copy.next
            i += 1

        return root.next
