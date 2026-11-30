# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxLineSum(self, root: TreeNode | None) -> int:
        if root is None:
            return 0

        lineSum = root.val + max(
            self.maxLineSum(root.left), 
            self.maxLineSum(root.right)
        )
        return max(0, lineSum) # line can be empty!

    def maxPathSum(self, root: TreeNode) -> int:
        # root is in max sum path
        mid_result = root.val + self.maxLineSum(root.left) + self.maxLineSum(root.right)

        # max sum path is in the left child
        left_result = self.maxPathSum(root.left) if root.left else float("-inf")

        # max sum path is in the right child
        right_result = self.maxPathSum(root.right) if root.right else float("-inf")

        return max(left_result, mid_result, right_result)