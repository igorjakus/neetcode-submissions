# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # preorder: 1 2 3 4 5 6 7
        # inorder:  3 2 4 1 6 5 7
        N = len(preorder)
        indexes = {x: i for i, x in enumerate(inorder)}
        self.cnt = 0

        def rec(l: int, r: int):
            if l > r:
                return None

            val = preorder[self.cnt] if self.cnt < N else None
            if val is None:
                return None

            self.cnt += 1

            return TreeNode(
                val,
                left=rec(l, indexes[val] - 1),
                right=rec(indexes[val] + 1, r),
            )

        return rec(0, N-1)
