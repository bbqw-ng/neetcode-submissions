# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        #we will go postorder-> left -> right -> current
        if not root:
            return
        if root.left or root.right:
            temp = root.left
            root.left = root.right
            root.right = temp
        self.invertTree(root.left)
        self.invertTree(root.right)
        return root

        #we will swap left and rights for each node.
        

        """1 -> 2 -> 4 -> 5 once no children, go back, swap 2's left and right (4) <-> (5) -> go back, goto right
        1 -> 3 -> 6 -> 7, swap 3 l and r (7-6) go back to root node swap elft and right
        """

        