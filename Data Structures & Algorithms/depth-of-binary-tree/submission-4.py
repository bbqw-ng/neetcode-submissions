# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))
        
        """
        1
        /   \
        2   3
                \
                4
        we have edge case if root is empty or None, depth is 0
        to get the max depth, we want to take the maximum depth for each left and right side.
        so from 1->4 thats a max depth of 3 while 1->2 is a max depth of 1
        if it is just a single node, then depth = 1 so normally we have a bseline of 1 and for each layer we have 1.
        maxDepth (1) - > 1+ max (1,2) =  1 + 2 = 3
        maxDepth (1) = 3 -> correct
        """