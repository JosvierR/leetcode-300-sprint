"""
Sprint Problem: 105
Problem: Copy List with Random Pointer
Pattern: Linked Lists
Difficulty: Medium
LeetCode: https://leetcode.com/problems/copy-list-with-random-pointer/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import Optional

class Node:
    def __init__(self, val=0, next=None, random=None):
        self.val = val
        self.next = next
        self.random = random

class Solution:
    def copyRandomList(self, head: Optional[Node]) -> Optional[Node]:
        if not head:
            return None
        current = head
        while current:
            copy = Node(current.val)
            copy.next = current.next
            current.next = copy
            current = copy.next
        current = head
        while current:
            if current.random:
                current.next.random = current.random.next
            current = current.next.next
        dummy = Node(0)
        tail = dummy
        current = head
        while current:
            copy = current.next
            current.next = copy.next
            tail.next = copy
            tail = copy
            current = current.next
        return dummy.next
