# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        self.count = 0
        def dfs(maxVal, root):
            if not root:
                return
            if root.val >= maxVal:
                self.count += 1
                maxVal = root.val
            left = dfs(maxVal, root.left)
            right = dfs(maxVal, root.right)
            return
        dfs(float('-inf'), root)
        return self.count