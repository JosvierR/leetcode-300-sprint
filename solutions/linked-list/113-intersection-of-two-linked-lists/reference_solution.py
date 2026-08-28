"""
Sprint Problem: 113
Problem: Intersection of Two Linked Lists
Pattern: Linked Lists
Difficulty: Easy
LeetCode: https://leetcode.com/problems/intersection-of-two-linked-lists/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def getIntersectionNode(
        self,
        headA: Optional[ListNode],
        headB: Optional[ListNode],
    ) -> Optional[ListNode]:
        if not headA or not headB:
            return None
        pointer_a = headA
        pointer_b = headB
        while pointer_a is not pointer_b:
            pointer_a = pointer_a.next if pointer_a else headB
            pointer_b = pointer_b.next if pointer_b else headA
        return pointer_a
