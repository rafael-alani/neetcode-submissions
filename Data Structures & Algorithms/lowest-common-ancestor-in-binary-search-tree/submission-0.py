# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # def lowestCommonAncestor(root: TreeNode, p: TreeNode, q: TreeNode) -> Optional[TreeNode]:   
        def contains(tree, subtree):
            if not tree:
                return False
            return tree.val == subtree.val
        
        if not root or root is p or root is q:
            return root
        
        left = self.lowestCommonAncestor(root.left, p, q) if root.left else None
        right = self.lowestCommonAncestor(root.right, p, q) if root.right else None

        if left and right:
            return root
        return left or right
        # return left or right

        contains_lq = contains(root.left, q)
        contains_lp = contains(root.left, p)
        contains_rq = contains(root.right, q)
        contains_rp = contains(root.right, p)

        if (contains_lq and contains_rp) or (contains_lp and contains_rq):
            return root
        else:
            return None
        # return lowestCommonAncestor(root, p, q)