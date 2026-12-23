# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        result = 0
        def dfs(maxSeen, root):
            nonlocal result
            if not root:
                return
            if root.val >= maxSeen:
                result += 1
            maxSeen = max(maxSeen, root.val)
            dfs(maxSeen, root.left)
            dfs(maxSeen, root.right)

            return

        dfs(root.val, root)
        return result