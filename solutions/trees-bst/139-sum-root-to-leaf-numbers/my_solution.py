"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

from typing import Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def sumNumbers(self, root: Optional[TreeNode]) -> int:
        def dfs(node: Optional[TreeNode], so_far: int) -> int:
            if node is None:
                return 0
            so_far = so_far * 10 + node.val
            if node.left is None and node.right is None:
                return so_far
            return dfs(node.left, so_far) + dfs(node.right, so_far)

        return dfs(root, 0)
