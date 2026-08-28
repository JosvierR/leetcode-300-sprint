"""
Sprint Problem: 156
Problem: Last Stone Weight
Pattern: Heap / Intervals / Greedy
Difficulty: Easy
LeetCode: https://leetcode.com/problems/last-stone-weight/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

import heapq
from typing import List

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = [-weight for weight in stones]
        heapq.heapify(heap)
        while len(heap) > 1:
            first = -heapq.heappop(heap)
            second = -heapq.heappop(heap)
            if first != second:
                heapq.heappush(heap, -(first - second))
        return -heap[0] if heap else 0
