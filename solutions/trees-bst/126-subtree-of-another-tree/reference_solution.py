"""
Sprint Problem: 126
Problem: Subtree of Another Tree
Pattern: Trees & BST
Difficulty: Easy
LeetCode: https://leetcode.com/problems/subtree-of-another-tree/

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
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if subRoot is None:
            return True
        if root is None:
            return False
        if self._same(root, subRoot):
            return True
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)

    def _same(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if p is None or q is None:
            return p is q
        return (
            p.val == q.val
            and self._same(p.left, q.left)
            and self._same(p.right, q.right)
        )
