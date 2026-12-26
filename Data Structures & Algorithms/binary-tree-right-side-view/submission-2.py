# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        q = collections.deque()
        q.append(root)
        result = []
        while q:
            aux = []
            for _ in range(len(q)):
                node = q.popleft()
                if node:
                    aux.append(node.val)
                    q.append(node.left)
                    q.append(node.right)
            if aux:
                result.append(aux[-1])
        return result

