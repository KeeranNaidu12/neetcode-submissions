# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        if not root:
            return True
        
        def check(node,low,high):
            if not node:
                return True
            left = node.left
            right = node.right
            if not (low < node.val < high):
                return False
            return check(left,low,node.val) and check(right,node.val,high)
        
        return check(root,float("-inf"),float("inf"))
