"""
Sprint Problem: 136
Problem: Symmetric Tree
Pattern: Trees & BST
Difficulty: Easy
LeetCode: https://leetcode.com/problems/symmetric-tree/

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
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:
        def mirrors(left: Optional[TreeNode], right: Optional[TreeNode]) -> bool:
            if left is None or right is None:
                return left is right
            return (
                left.val == right.val
                and mirrors(left.left, right.right)
                and mirrors(left.right, right.left)
            )

        return root is None or mirrors(root.left, root.right)
