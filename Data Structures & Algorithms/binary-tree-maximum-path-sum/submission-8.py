# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        #explanation =  we want to keep a running max sum. If none: return 0
        # we calculate the left and right sides
        # we find the local max of that node, that can either be the curr + l, curr + r, curr+ both, or just curr
        # NOTE: if a path is to a single adjacent node, if you take both left and right, you cannot go up, that is why we
        # cannot bring the max between (curr, l, r) back up, because then our path splits -> which is why we save that max
        # if it is a max, but we want to keep searching, so we take either only the curr  val up, or curr + l or curr + r
        # then after finding local max, we compare it to the max_sum, then take the max as the max_sum
        # as we said earlier we return the either the curr node val or the curr nnode val + max between left and right.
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