# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        #bfs, but we only care about the last node in the layer because thats the node that we can see, since its from left to right, inorder.
        if not root:
            return []
        res = []
        queue = collections.deque()
        queue.append(root)
        
        while queue:
            #this is each layer.
            qLen = len(queue)
            layer = []
            for x in range(qLen):
                node = queue.popleft()
                if not queue:
                    res.append(node.val)
                if node.left:
                    layer.append(node.left)
                if node.right:
                    layer.append(node.right)
            if layer:
                queue.extend(layer)
        return res