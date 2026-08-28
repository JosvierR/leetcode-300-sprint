"""
Sprint Problem: 115
Problem: Reverse Nodes in k Group
Pattern: Linked Lists
Difficulty: Hard
LeetCode: https://leetcode.com/problems/reverse-nodes-in-k-group/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        group_prev = dummy
        while True:
            kth = group_prev
            for _ in range(k):
                kth = kth.next
                if not kth:
                    return dummy.next
            group_next = kth.next
            prev = group_next
            current = group_prev.next
            while current is not group_next:
                nxt = current.next
                current.next = prev
                prev = current
                current = nxt
            new_tail = group_prev.next
            group_prev.next = kth
            group_prev = new_tail
