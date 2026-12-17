# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root: return []

        res = []
        q = deque()
        q.append(root)

        while q:
            layer = deque()
            layer_list = []

            while q:
                node = q.popleft()
                layer_list.append(node.val)
                if node.left:
                    layer.append(node.left)
                if node.right:
                    layer.append(node.right)
            
            res.append(layer_list)
            q.extend(layer)

        return res