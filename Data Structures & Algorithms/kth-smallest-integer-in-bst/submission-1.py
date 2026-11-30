# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        order = []

        def inorder(root: TreeNode | None) -> list[TreeNode]:
            if root is None or len(order) >= k:
                return
            
            inorder(root.left)
            order.append(root.val)
            inorder(root.right)

        inorder(root)
        # print(order)
        return order[k - 1]

