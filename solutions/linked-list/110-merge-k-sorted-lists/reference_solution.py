"""
Sprint Problem: 110
Problem: Merge k Sorted Lists
Pattern: Linked Lists
Difficulty: Hard
LeetCode: https://leetcode.com/problems/merge-k-sorted-lists/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

import heapq
from typing import List, Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        heap: list[tuple[int, int, ListNode]] = []
        unique = 0
        for node in lists:
            if node:
                heapq.heappush(heap, (node.val, unique, node))
                unique += 1
        dummy = ListNode(0)
        tail = dummy
        while heap:
            value, _, node = heapq.heappop(heap)
            tail.next = node
            tail = node
            if node.next:
                heapq.heappush(heap, (node.next.val, unique, node.next))
                unique += 1
        return dummy.next
