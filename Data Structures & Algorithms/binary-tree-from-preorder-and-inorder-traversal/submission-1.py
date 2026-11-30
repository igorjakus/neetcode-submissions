# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        N = len(preorder)
        indexes = {x: i for i, x in enumerate(inorder)}
        self.cnt = 0

        def rec(l: int, r: int):
            if l > r:
                return None

            val = preorder[self.cnt]
            self.cnt += 1

            return TreeNode(
                val,
                left=rec(l, indexes[val] - 1),
                right=rec(indexes[val] + 1, r),
            )

        return rec(0, N-1)
