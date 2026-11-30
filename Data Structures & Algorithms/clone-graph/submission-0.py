"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        # input:  node 1 with adjacency list
        # output: same format but deep copy

        if node is None:
            return None
        if not node.neighbors:
            return Node(1, [])

        deep_copies = dict()

        def dfs(v: Node):
            v_copy = Node(v.val, [])
            deep_copies[v.val] = v_copy

            for w in v.neighbors:
                if deep_copies.get(w.val, None) is None:
                    w_copy = dfs(w)
                else:
                    w_copy = deep_copies[w.val]
                v_copy.neighbors.append(w_copy)

            return v_copy
        
        return dfs(node)
