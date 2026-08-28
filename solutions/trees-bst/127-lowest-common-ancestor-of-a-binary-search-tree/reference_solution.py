"""
Sprint Problem: 127
Problem: Lowest Common Ancestor of a Binary Search Tree
Pattern: Trees & BST
Difficulty: Medium
LeetCode: https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        current = root
        while current:
            if p.val < current.val and q.val < current.val:
                current = current.left
            elif p.val > current.val and q.val > current.val:
                current = current.right
            else:
                return current
