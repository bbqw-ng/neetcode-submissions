# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.max_sum = float('-inf')
        def dfs(root):
            if root is None:
                return 0
            l,r = dfs(root.left), dfs(root.right)
            local_max = max((root.val + l + r), (root.val + l), (root.val + r), root.val)
            self.max_sum = max(self.max_sum, local_max)
            return max(root.val, root.val + max(l,r))
        dfs(root)
        return self.max_sum