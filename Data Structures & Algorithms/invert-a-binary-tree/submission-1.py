# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

""" Problem:
* invert binary tree
* return its root
* root stays the same
* can be 0 nodes, but <= 101

Constraints:
* 0 <= n <= 100 
* -100 <= values <= 100

Checklist:
* test cases
* edge cases
* time and memory complexity
* code readability / formatting / variable names
* one last check through code

Solution:
solution 1:
* check whether its empty node
* swap left and right pointers
* recursively invert left and right subtree
* carefully check if it isn't going to None nodes
"""

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None

        root.left, root.right = root.right, root.left
        self.invertTree(root.left)
        self.invertTree(root.right)
        return root