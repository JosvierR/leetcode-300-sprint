"""
Sprint Problem: 153
Problem: Find Median from Data Stream
Pattern: Heap / Intervals / Greedy
Difficulty: Hard
LeetCode: https://leetcode.com/problems/find-median-from-data-stream/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

import heapq

class MedianFinder:
    def __init__(self):
        self.lo = []
        self.hi = []

    def addNum(self, num: int) -> None:
        heapq.heappush(self.lo, -num)
        heapq.heappush(self.hi, -heapq.heappop(self.lo))
        if len(self.hi) > len(self.lo):
            heapq.heappush(self.lo, -heapq.heappop(self.hi))

    def findMedian(self) -> float:
        if len(self.lo) > len(self.hi):
            return float(-self.lo[0])
        return (-self.lo[0] + self.hi[0]) / 2.0
