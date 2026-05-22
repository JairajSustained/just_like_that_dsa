# Definition for a binary tree node.
from typing import Optional
from collections import deque
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        stack = deque()
        prev = None
        curr = root

        while stack or curr:
            if curr:
                stack.append(curr)
                curr = curr.left
            else:
                curr = stack.pop()
                if prev is not None and curr.val <= prev:
                    return False
                prev = curr.val
                curr = curr.right
        return True
        
            


root = TreeNode(2, TreeNode(1), TreeNode(3))
print(Solution().isValidBST(root))



        

