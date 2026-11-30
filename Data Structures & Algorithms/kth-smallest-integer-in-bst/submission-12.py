# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.count = k
        self.ans = None
        def inorder(root):
            if not root or self.ans:
                return
            inorder(root.left)
            if self.count == 1:
                self.count -= 1
                self.ans = root.val
                return
            self.count -= 1
            inorder(root.right)
            return
        inorder(root)
        return self.ans