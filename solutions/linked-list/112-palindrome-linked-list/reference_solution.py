"""
Sprint Problem: 112
Problem: Palindrome Linked List
Pattern: Linked Lists
Difficulty: Easy
LeetCode: https://leetcode.com/problems/palindrome-linked-list/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        if not head or not head.next:
            return True
        slow = head
        fast = head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        second = slow.next
        prev = None
        while second:
            nxt = second.next
            second.next = prev
            prev = second
            second = nxt
        left = head
        right = prev
        while right:
            if left.val != right.val:
                return False
            left = left.next
            right = right.next
        return True
