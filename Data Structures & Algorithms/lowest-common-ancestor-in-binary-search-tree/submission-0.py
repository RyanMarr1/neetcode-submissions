# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        left, right = min(p.val,q.val), max(p.val,q.val)
        while (root.val > right or root.val < left):
            if root.val < left:
                root = root.right
            else:
                root = root.left
        return root
