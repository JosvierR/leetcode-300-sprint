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
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        remaining = k
        answer = 0

        def inorder(node: Optional[TreeNode]) -> None:
            nonlocal remaining, answer
            if node is None or remaining == 0:
                return
            inorder(node.left)
            if remaining == 0:
                return
            remaining -= 1
            if remaining == 0:
                answer = node.val
                return
            inorder(node.right)

        inorder(root)
        return answer
