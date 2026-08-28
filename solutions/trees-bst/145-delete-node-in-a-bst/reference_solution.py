"""
Sprint Problem: 145
Problem: Delete Node in a BST
Pattern: Trees & BST
Difficulty: Medium
LeetCode: https://leetcode.com/problems/delete-node-in-a-bst/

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
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        if root is None:
            return None
        if key < root.val:
            root.left = self.deleteNode(root.left, key)
            return root
        if key > root.val:
            root.right = self.deleteNode(root.right, key)
            return root
        if root.left is None:
            return root.right
        if root.right is None:
            return root.left
        successor = root.right
        while successor.left is not None:
            successor = successor.left
        root.val = successor.val
        root.right = self.deleteNode(root.right, successor.val)
        return root
