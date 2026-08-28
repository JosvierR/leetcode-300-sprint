"""
Sprint Problem: 118
Problem: Partition List
Pattern: Linked Lists
Difficulty: Medium
LeetCode: https://leetcode.com/problems/partition-list/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def partition(self, head: Optional[ListNode], x: int) -> Optional[ListNode]:
        less_dummy = ListNode(0)
        greater_dummy = ListNode(0)
        less = less_dummy
        greater = greater_dummy
        current = head
        while current:
            if current.val < x:
                less.next = current
                less = current
            else:
                greater.next = current
                greater = current
            current = current.next
        greater.next = None
        less.next = greater_dummy.next
        return less_dummy.next
