# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        #i want to go postorder
        #left , right, curreutn -> we find subtrees first before curr
        if not root:
            return 0
        #so we want to get the depth of the two sides + 1 (for the current depth)
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))




        
        