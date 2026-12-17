# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
import collections
class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        def height(root):
            if not root:
                return 0
            
            left = height(root.left)
            right = height(root.right)
            if left == -1 or right == -1:
                return -1
            
            if abs(left - right) > 1:
                return -1
            
            return max(left, right) + 1
        
        return height(root) != -1 
        # def isMoreBalanced(root, parentHasOneChild: bool):
        #     if not root:
        #         return True

        #     hasOneChild = False
        #     if (not root.left and root.right) or (root.left and not root.right):
        #         if parentHasOneChild:
        #             return False
        #         else:
        #             hasOneChild = True
            
        #     # left_balanced = isMoreBalanced(root.left, hasOneChild)
        #     # if not left_balanced:
        #     #     return False
            
        #     # right_balanced = isMoreBalanced(root.right, hasOneChild)
        #     #     return False
            
        #     # return True

        #     return isMoreBalanced(root.left, hasOneChild) and isMoreBalanced(root.right, hasOneChild)
        
        # return isMoreBalanced(root, False)
        # queue = deque()
        # layer_nodes = 2
        # complete_layer = True
        # queue.append(root)
        # while queue:
        #     q = deque()
        #     while queue:
        #         curr = queue.pop()
        #         if not curr:
        #             continue
        #         if curr.left:
        #             q.append(curr.left) 
        #         if curr.right:
        #             q.append(curr.right)
            
        #     if layer_nodes != len(q):
        #         if complete_layer:
        #             complete_layer = False
        #         else:
        #             return False
                
        #     layer_nodes *= 2
        #     queue = q
        
        # return True