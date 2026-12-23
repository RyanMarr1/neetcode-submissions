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
        dq = deque([root])
        result = []
        while dq:
            for i in range(len(dq)):
                curr = dq.popleft()
                if curr.right:
                    dq.append(curr.right)
                if curr.left:
                    dq.append(curr.left)
                if i == 0:
                    result.append(curr.val)
        
        return result
