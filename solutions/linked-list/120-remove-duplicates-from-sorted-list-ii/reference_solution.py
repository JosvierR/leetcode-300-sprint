"""
Sprint Problem: 120
Problem: Remove Duplicates from Sorted List II
Pattern: Linked Lists
Difficulty: Medium
LeetCode: https://leetcode.com/problems/remove-duplicates-from-sorted-list-ii/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        prev = dummy
        current = head
        while current:
            if current.next and current.val == current.next.val:
                duplicate_val = current.val
                while current and current.val == duplicate_val:
                    current = current.next
                prev.next = current
            else:
                prev = current
                current = current.next
        return dummy.next
