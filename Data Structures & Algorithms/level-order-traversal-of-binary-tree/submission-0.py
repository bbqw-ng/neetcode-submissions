# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        result = []
        q = collections.deque()
        q.append(root)
        while q:
            aux = []
            for x in range(len(q)):
                node = q.popleft()
                aux.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            result.append(aux)
        return result

        '''
      >  [[1],[2,3],[4,5,6,7]]

        '''

                
