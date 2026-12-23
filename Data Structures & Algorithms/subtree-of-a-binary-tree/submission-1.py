# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSametree(self, p, q):
        if p is None and q is None:
            return True
        if p is None or q is None or p.val != q.val:
            return False
        return self.isSametree(p.left, q.left) and self.isSametree(p.right, q.right)

    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        #edge case if there is no subroot: its always going to be true
        if subRoot is None:
            return True
        #edge case 2: if there is a subroot but no root, its always going to be fale
        if root is None:
            return False
        #if (root) at the point that its on currently root and subroot are the same tree its true
        if self.isSametree(root, subRoot):
            return True
        #we only need one instance of the trees being the same to be true
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
