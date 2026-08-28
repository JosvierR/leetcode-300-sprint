"""
Sprint Problem: 122
Problem: Maximum Depth of Binary Tree
Pattern: Trees & BST
Difficulty: Easy
LeetCode: https://leetcode.com/problems/maximum-depth-of-binary-tree/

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
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))
