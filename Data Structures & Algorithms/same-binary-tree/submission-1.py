# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not p and not q:
            return True
        p_order = []
        q_order = []
        def dfs(root, store):
            if not root:
                store.append(None)
                return
            dfs(root.left, store)
            dfs(root.right, store)
            store.append(root.val)
        dfs(p, p_order)
        dfs(q, q_order)
        return p_order == q_order
            
            
            
    

