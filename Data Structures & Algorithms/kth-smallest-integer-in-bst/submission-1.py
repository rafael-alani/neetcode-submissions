# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # dfs with count of new nodes
        # visited = set() 
        count = 0
        def dfs(root):
            nonlocal count
            # if k - count == 0 and root not in visited:
                # return root
            
            leftN = dfs(root.left) if root.left else None
            if leftN:
                return leftN

            # visited.add(root)
            count += 1
            if count == k:
                return root

            rightN = dfs(root.right) if root.right else None
            return rightN

        return dfs(root).val
            