# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
import math

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        # if not root: return True
        # q = deque()
        # q.append(root)

        # def dfs(root, parent_val, gt: bool = False):
        #     if not root:
        #         return True
            
        #     diff = parent_val - root.val
        #     if diff >= 0 and not gt:
        #         return False
        #     if diff <= 0 and gt:
        #         return False

        #     return dfs(root.left, root.val, True) and dfs(root.right, root.val)

        def dfs(root, lb, ub):
            if not root:
                return True
            if root.val <= lb or root.val >= ub:
                return False
            # diff = parent_val - root.val
            # if diff >= 0 and not gt:
            #     return False
            # if diff <= 0 and gt:
            #     return False

            # return dfs(root.left, root.val, True) and dfs(root.right, root.val)
            return dfs(root.left, lb, root.val) and dfs(root.right, root.val, ub)

        return dfs (root, -math.inf, math.inf)
