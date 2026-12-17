# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        def countDepth(depth, root):
            if not root:
                return depth
            
            depth = depth + 1
            left = countDepth(depth, root.left) if root.left else depth
            right = countDepth(depth, root.right) if root.right else depth

            return max(left, right)
        
        return countDepth(0, root)