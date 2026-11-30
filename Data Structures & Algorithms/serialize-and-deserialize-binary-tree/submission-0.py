# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# [[None, 2, None], 1, [[None,4 None], 3, [None, 5, None]]

class Codec:
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        if root is None:
            return "None"
        return f"[{self.serialize(root.left)}, {root.val}, {self.serialize(root.right)}]"
    
    def decode_list(self, data: list | None) -> TreeNode | None:
        if data is None:
            return None

        left, val, right = data
        return TreeNode(val, self.decode_list(left), self.decode_list(right))

    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        lst = eval(data)
        return self.decode_list(lst)