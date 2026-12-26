# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        h = []
        def dfs(root):
            if root is None:
                return
            l,r = dfs(root.left), dfs(root.right)
            heapq.heappush(h, root.val)
        dfs(root)
        for x in range(k):
            val = heapq.heappop(h)
            print(val)
            if x != k-1:
                continue
            return val
            
