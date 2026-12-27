# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.untilK = k
        self.result = None
        def dfs(root):
            if root is None or self.result:
                return
            dfs(root.left)
            self.untilK -= 1
            if self.untilK == 0:
                self.result = root.val
            dfs(root.right)
        dfs(root)
        return self.result

        '''
                2
            /       \
            1       3

            dfs(2):

        '''


