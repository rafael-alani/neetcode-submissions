# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        def diameterTree(root):
            if not root:
                return [0, 0]
            
            l = max_branch_l, max_l = diameterTree(root.left)
            r = max_branch_r, max_r = diameterTree(root.right)
            
            max_branch = max(max_branch_l, max_branch_r) + 1
            maximum = max_branch_l + max_branch_r
            now = max_branch, maximum

            return [max_branch, max(max_l, max_r, maximum)]
            # return [l, r, now].sorted(key = lambda x: x[1])
            
        return diameterTree(root)[1]
        
