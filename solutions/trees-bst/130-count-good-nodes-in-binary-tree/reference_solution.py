"""
Sprint Problem: 130
Problem: Count Good Nodes in Binary Tree
Pattern: Trees & BST
Difficulty: Medium
LeetCode: https://leetcode.com/problems/count-good-nodes-in-binary-tree/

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
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node: Optional[TreeNode], path_max: int) -> int:
            if node is None:
                return 0
            good = 1 if node.val >= path_max else 0
            next_max = max(path_max, node.val)
            return good + dfs(node.left, next_max) + dfs(node.right, next_max)

        return dfs(root, root.val)
