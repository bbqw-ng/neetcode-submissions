# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        self.goodNodes = 0
        def dfs(root, check):
            if root is None:
                return
            dfs(root.left, max(check, root.val))
            dfs(root.right, max(check, root.val))
            if root.val >= check:
                self.goodNodes += 1
        dfs(root, root.val)
        return self.goodNodes
        
        
