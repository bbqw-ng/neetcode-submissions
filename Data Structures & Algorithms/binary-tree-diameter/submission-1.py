# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        max_diameter = [0]
        def dfs(root):
            if not root:
                return 0
            left = dfs(root.left)
            right = dfs(root.right)
            #diameter calculation is total between right and left side
            diameter = left + right
            #we see if we found a new max diameter (total between left and right trees)
            max_diameter[0] = max(max_diameter[0], diameter)
            # 1+ max(left,right) -> is the formula for height we reutnr height instead of diameter of each subtree 
            return 1 + max(left, right)
        dfs(root)
        return max_diameter[0]


        """
            1 
                \
                2 - > 1 + max(2,1) -> 3 maxDiam = 3
                /   \
                3   4
                /
                5
        diam(1) -> 1 +3
        dfs(2) -> 1+ 2 -> 3
        we want to find the greatest diameter between two nodes in the tree
        diameter is based on how many edges away a node is from another node
        root is not always goijng to have the greatest diameter.
        to calculate the edges from a subtree, we need to find the depth of the left and right sides.
        the depth of a node is 1.
        
        """
