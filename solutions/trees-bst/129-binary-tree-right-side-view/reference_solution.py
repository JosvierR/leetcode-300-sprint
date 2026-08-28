"""
Sprint Problem: 129
Problem: Binary Tree Right Side View
Pattern: Trees & BST
Difficulty: Medium
LeetCode: https://leetcode.com/problems/binary-tree-right-side-view/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from collections import deque
from typing import List, Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if root is None:
            return []
        view: List[int] = []
        queue = deque([root])
        while queue:
            level_size = len(queue)
            for index in range(level_size):
                node = queue.popleft()
                if index == level_size - 1:
                    view.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
        return view
