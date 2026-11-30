# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        queue = deque([])
        levels = []

        queue.append((root, 0))

        while queue:
            node, level = queue.popleft()

            if node is None:
                continue

            queue.append((node.left, level + 1))
            queue.append((node.right, level + 1))
            
            if len(levels) == level:
                levels.append([])
            
            levels[level].append(node.val)

        return levels