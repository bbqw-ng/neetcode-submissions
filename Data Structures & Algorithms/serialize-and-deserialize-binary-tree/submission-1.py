# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        def dfs(root):
            #we want to do process current by adding it into serialized, then going left and then right
            if root is None:
                return ['n']
            #this would return a concatenation of arrays in correct order.
            return [str(root.val)] + dfs(root.left) + dfs(root.right)
        self.serialized = dfs(root)
        exportString = "'".join(self.serialized)
        return exportString




        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        print(data)
        self.deserialized = data.split("'")
        self.deserialized_index = 0
        def createTree():
            val = self.deserialized[self.deserialized_index]
            self.deserialized_index += 1
            if val == "n":
                return
            root = TreeNode(int(val))
            root.left = createTree()
            root.right = createTree()
            return root
        root = createTree()
        return root

