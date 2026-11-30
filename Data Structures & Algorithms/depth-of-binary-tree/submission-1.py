# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

"""
Problem:
* given the root of binary tree
* return it's depth 
* depth is number of nodes along the longest path
  from the root down to farthest leaf
* None -> 0

Constraints:
* 0 <= n <= 100, where n is number of nodes
* -100 <= values <= 100

Checklist:
* test cases
* edge cases
* None -> 0
* no memory errors (None nodes)
* time and memory complexity
* code readability / formatting / variable names

Solution:
* None -> 0
* max(root.left, root.right) + 1
"""

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))
