# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        # we are looking for height and the difference between the left and right sides heights of every subtree the difference can be no bigger than 1
        def dfs(root):
            if not root:
                return 0
            l,r = dfs(root.left), dfs(root.right)
            #doing is False checks for strict boolean inequality instead of checking for value equalities like 0 == False which would be true and not what we want.
            if l is False or r is False:
                return False
            diff = abs(l-r)
            if diff > 1:
                return False
            return 1 + max(l,r)
        result = dfs(root)
        if result is False:
            return result
        return True
