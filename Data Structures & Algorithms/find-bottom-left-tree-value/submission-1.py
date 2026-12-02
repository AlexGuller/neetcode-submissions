# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def findBottomLeftValue(self, root: Optional[TreeNode]) -> int:
        # BFS
        # keep adding each level to array
        # output the last level leftmost value
        arr = []
        if not root:
            return root
        q = collections.deque([root])
        while q:
            lenQ = len(q)
            currArr = []
            while lenQ > 0:
                currNode = q.popleft()
                currArr.append(currNode.val)
                if currNode.left:
                    q.append(currNode.left)
                if currNode.right:
                    q.append(currNode.right)
                lenQ -= 1
            arr.append(currArr)
        return arr[-1][0]