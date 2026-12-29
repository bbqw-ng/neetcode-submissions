# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        #we will need both the preorder and inorder lists.
        self.preorder_index = 0
        #we will use preorder to determine which value we use while we use the inorder dict to validate.
        self.inorder_index_dict =  {key:index for index, key in enumerate(inorder)}

        #we will have a dfs to build the tree recursively,
        #we start with 0, and the length of the array as our right maximum bound.
        def buildTree(left, right):
            if left > right:
                return None
            current_root_val = preorder[self.preorder_index]
            self.preorder_index += 1
            root = TreeNode(current_root_val)

            root.left =  buildTree(left, self.inorder_index_dict[current_root_val] - 1)
            root.right = buildTree(self.inorder_index_dict[current_root_val] + 1, right)
            return root
            
        #for the recursive function, our base case / None case will be when the min range index and max range index criss cross l > r

        return buildTree(0, len(preorder)-1)
            
