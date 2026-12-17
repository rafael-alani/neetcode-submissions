# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # search for subroot root
        # use same traversal method on both
        # if not root and not subRoot:
        #     return True
        # if not root or not subRoot:
        #     return False
            
        def isSameTree(r1, r2) -> bool:
            if not r1 and not r2:
                return True
            if not r1 or not r2:
                return False

            if r1.val != r2.val:
                return False
            
            return isSameTree(r1.left, r2.left) and isSameTree(r1.right, r2.right)

        
        current = isSameTree(root, subRoot) if root.val == subRoot.val else False
        left = self.isSubtree(root.left, subRoot) if root.left else False
        right = self.isSubtree(root.right, subRoot) if root.right else False

        return left or right or current