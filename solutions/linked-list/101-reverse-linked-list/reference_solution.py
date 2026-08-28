"""
Sprint Problem: 101
Problem: Reverse Linked List
Pattern: Linked Lists
Difficulty: Easy
LeetCode: https://leetcode.com/problems/reverse-linked-list/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        current = head
        while current:
            nxt = current.next
            current.next = prev
            prev = current
            current = nxt
        return prev
