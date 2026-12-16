# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True
        
        def dfs(root):
            if not root:
                return 0
            left = dfs(root.left)
            right = dfs(root.right)
            if left is False or right is False:
                return False
            print("----")
            print(root.val)
            print(left)
            print(right)
            diff = abs(left-right)
            print(diff)
            print("----")
            if diff > 1:
                return False
            return 1 + max(left,right)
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


            
            
