# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def dfs(root: TreeNode | None, a: int, b: int) -> bool:
            if not root:
                return True

            if not a < root.val < b:
                return False
            
            return (
                dfs(root.left, a, min(b, root.val)) and
                dfs(root.right, max(a, root.val), b)
            )

        return dfs(root, float("-inf"), float("inf"))
