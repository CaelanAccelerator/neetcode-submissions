# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        def dfs(root):
            if not root:
                return None
            if root == p:
                return p
            if root == q:
                return q
            l = dfs(root.left)
            r = dfs(root.right)
            if l in (p,q) and r in (p,q):
                return root
            return l or r
        return dfs(root)
            
        