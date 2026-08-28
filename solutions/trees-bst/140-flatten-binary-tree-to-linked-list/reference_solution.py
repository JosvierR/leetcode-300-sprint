"""
Sprint Problem: 140
Problem: Flatten Binary Tree to Linked List
Pattern: Trees & BST
Difficulty: Medium
LeetCode: https://leetcode.com/problems/flatten-binary-tree-to-linked-list/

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
    def flatten(self, root: Optional[TreeNode]) -> None:
        prev: Optional[TreeNode] = None

        def dfs(node: Optional[TreeNode]) -> None:
            nonlocal prev
            if node is None:
                return
            dfs(node.right)
            dfs(node.left)
            node.right = prev
            node.left = None
            prev = node

        dfs(root)
