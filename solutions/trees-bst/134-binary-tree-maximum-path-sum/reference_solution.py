"""
Sprint Problem: 134
Problem: Binary Tree Maximum Path Sum
Pattern: Trees & BST
Difficulty: Hard
LeetCode: https://leetcode.com/problems/binary-tree-maximum-path-sum/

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
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        best = float("-inf")

        def max_gain(node: Optional[TreeNode]) -> int:
            nonlocal best
            if node is None:
                return 0
            left_gain = max(0, max_gain(node.left))
            right_gain = max(0, max_gain(node.right))
            best = max(best, left_gain + right_gain + node.val)
            return node.val + max(left_gain, right_gain)

        max_gain(root)
        return int(best)
