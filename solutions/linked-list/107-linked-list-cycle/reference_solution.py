"""
Sprint Problem: 107
Problem: Linked List Cycle
Pattern: Linked Lists
Difficulty: Easy
LeetCode: https://leetcode.com/problems/linked-list-cycle/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                return True
        return False
