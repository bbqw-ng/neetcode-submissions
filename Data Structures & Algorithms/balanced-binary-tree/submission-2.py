# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        #edge case to see if tree if empty, meaning balanced
        if not root:
            return True
        def dfs(root):
            #our base case
            if not root:
                return 0
            left = dfs(root.left)
            right = dfs(root.right)
            #we have this conditional to see if the previous return was False, if it is we chain it up since it is not a balanced tree
            if left is False or right is False:
                return False
            #we see if the difference is greater than 1 
            diff = abs(left-right)
            if diff > 1:
                return False
            #return the height to calculate the next difference
            return 1 + max(left,right)
        #result can be a number or False
        result = dfs(root)
        if not result:
            return False
        return True
            
        """
            1
            /   \
            2   3
                /
                4
            dfs(1) -> 1, 2
            1 - 2 = -1
            
            
            for each subtree, we need to see if the difference between the two trees are greater than 1
            if greater return false immediately, if not keep return the height of tree and go up a layer.
            height = 1 + max(left, right)
        """


            
            
