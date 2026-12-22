# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def sameTree(self, p, q):
        if p is None and q is None:
            return True
        if p is None or q is None or p.val != q.val:
            return False
        return self.sameTree(p.left, q.left) and self.sameTree(p.right, q.right)

    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        #edge case -> if subroot none, means all empty leaf nodes are subroots
        if subRoot is None:
            return True
        #edge cas -> if root is none while subroot is something, that means there is nothing in the root that = subroot
        if root is None:
            return False
        #edge case: if subRoot and root are same -> true
        if self.sameTree(root, subRoot):
            return True   
        #we just need one side to either the same -> either the left node or right node is equal to start of subroot
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
