from typing import Optional
from collections import deque
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:
        prev, res = None, float("inf")

        def dfs(node):
            if not node:
                return
            
            dfs(node.left)

            nonlocal prev,res
            if prev:
                res = min(res, abs(node.val - prev.val))
            prev=node
            dfs(node.right)
        dfs(root)
        return res

            

root = TreeNode(4)
root.left = TreeNode(2)
root.right = TreeNode(6)
root.left.left = TreeNode(1)
root.left.right = TreeNode(3)
s = Solution()
print(s.getMinimumDifference(root))

root = TreeNode(1)
root.left = TreeNode(0)
root.right = TreeNode(48)
root.right.left = TreeNode(12)
root.right.right = TreeNode(49)
s = Solution()
print(s.getMinimumDifference(root))
