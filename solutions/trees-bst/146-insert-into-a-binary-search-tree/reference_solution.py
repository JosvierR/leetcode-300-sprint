"""
Sprint Problem: 146
Problem: Insert into a Binary Search Tree
Pattern: Trees & BST
Difficulty: Medium
LeetCode: https://leetcode.com/problems/insert-into-a-binary-search-tree/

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
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        if root is None:
            return TreeNode(val)
        if val < root.val:
            root.left = self.insertIntoBST(root.left, val)
        else:
            root.right = self.insertIntoBST(root.right, val)
        return root
