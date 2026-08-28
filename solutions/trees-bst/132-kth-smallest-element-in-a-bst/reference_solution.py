"""
Sprint Problem: 132
Problem: Kth Smallest Element in a BST
Pattern: Trees & BST
Difficulty: Medium
LeetCode: https://leetcode.com/problems/kth-smallest-element-in-a-bst/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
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
