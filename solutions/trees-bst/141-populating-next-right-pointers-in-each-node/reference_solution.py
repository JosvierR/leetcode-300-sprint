"""
Sprint Problem: 141
Problem: Populating Next Right Pointers in Each Node
Pattern: Trees & BST
Difficulty: Medium
LeetCode: https://leetcode.com/problems/populating-next-right-pointers-in-each-node/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import Optional

class Node:
    def __init__(
        self,
        val: int = 0,
        left: "Node" = None,
        right: "Node" = None,
        next: "Node" = None,
    ):
        self.val = val
        self.left = left
        self.right = right
        self.next = next

class Solution:
    def connect(self, root: Optional[Node]) -> Optional[Node]:
        if root is None:
            return None
        leftmost = root
        while leftmost.left is not None:
            cursor = leftmost
            while cursor is not None:
                cursor.left.next = cursor.right
                if cursor.next is not None:
                    cursor.right.next = cursor.next.left
                cursor = cursor.next
            leftmost = leftmost.left
        return root
