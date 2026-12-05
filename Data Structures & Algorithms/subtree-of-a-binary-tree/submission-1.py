# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def isEqual(a, b):
            if a is None and b is None:
                return True

            elif a is None or b is None:
                return False

            return (
                a.val == b.val and 
                isEqual(a.left, b.left) and 
                isEqual(a.right, b.right)
            )

        stack = [root]

        while stack:
            node = stack.pop()

            if isEqual(node, subRoot):
                return True
            
            if node is not None:
                stack.append(node.left)
                stack.append(node.right)

        return False


