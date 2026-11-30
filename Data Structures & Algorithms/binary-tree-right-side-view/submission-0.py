# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        result = []
        queue = deque()

        queue.append((root, 0))
        last_level = -1

        while queue:
            node, level = queue.popleft()
            if node is None:
                continue

            if level > last_level:
                last_level += 1
                result.append(node.val)
                        
            queue.append((node.right, level + 1))
            queue.append((node.left,  level + 1))
        
        return result
