"""
Sprint Problem: 151
Problem: Kth Largest Element in an Array
Pattern: Heap / Intervals / Greedy
Difficulty: Medium
LeetCode: https://leetcode.com/problems/kth-largest-element-in-an-array/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

import heapq
from typing import List

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap: List[int] = []
        for value in nums:
            heapq.heappush(heap, value)
            if len(heap) > k:
                heapq.heappop(heap)
        return heap[0]
