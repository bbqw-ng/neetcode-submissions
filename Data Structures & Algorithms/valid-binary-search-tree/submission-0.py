# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        #1 -> [-inf, 2)
        #3 -> (2, -inf]
        def dfs(root, minRange, maxRange):
            if root is None:
                return True
            if not (minRange < root.val < maxRange):
                return False
            return dfs(root.left, minRange, root.val) and dfs(root.right, root.val, maxRange)
        return dfs(root, float('-inf'), float('inf'))

        """
                3
            /   |   \
            1       4
        /   |   \/  |   \
        0       2
        """ 

            
            
            

        
        
            
            

        