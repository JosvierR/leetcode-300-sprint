"""
Sprint Problem: 139
Problem: Sum Root to Leaf Numbers
Pattern: Trees & BST
Difficulty: Medium
LeetCode: https://leetcode.com/problems/sum-root-to-leaf-numbers/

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
    def sumNumbers(self, root: Optional[TreeNode]) -> int:
        def dfs(node: Optional[TreeNode], so_far: int) -> int:
            if node is None:
                return 0
            so_far = so_far * 10 + node.val
            if node.left is None and node.right is None:
                return so_far
            return dfs(node.left, so_far) + dfs(node.right, so_far)

        return dfs(root, 0)
