"""
Sprint Problem: 142
Problem: Binary Search Tree Iterator
Pattern: Trees & BST
Difficulty: Medium
LeetCode: https://leetcode.com/problems/binary-search-tree-iterator/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List, Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class BSTIterator:
    def __init__(self, root: Optional[TreeNode]):
        self.stack: List[TreeNode] = []
        self._push_left_spine(root)

    def _push_left_spine(self, node: Optional[TreeNode]) -> None:
        while node is not None:
            self.stack.append(node)
            node = node.left

    def next(self) -> int:
        node = self.stack.pop()
        self._push_left_spine(node.right)
        return node.val

    def hasNext(self) -> bool:
        return bool(self.stack)
