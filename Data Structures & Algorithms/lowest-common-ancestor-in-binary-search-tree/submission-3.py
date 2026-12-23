# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        result = [0]
        def LCA(root, p, q):
            if root is None:
                return None
            l = LCA(root.left, p, q)
            r = LCA(root.right, p, q)
            print(root.val, l, r, result)
            if l is True and r is True:
                result[0] = root.val
                return True
            if l is True or r is True:
                print(l,r)
                if root.val == p.val or root.val == q.val:
                    print(root.val)
                    result[0] = root.val
                    return True
                return True
            if root.val == p.val or root.val == q.val:
                return True
        LCA(root, p, q)
        return TreeNode(result[0])
        '''
                5
                /\
                3 8
                /\ /\
                14 79
                \
                2
                LCA(5) -> LCA(3), LCA(8)
                LCA(3) -> False, True

        '''

