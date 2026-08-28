"""
Sprint Problem: 161
Problem: Divide Intervals Into Minimum Number of Groups
Pattern: Heap / Intervals / Greedy
Difficulty: Medium
LeetCode: https://leetcode.com/problems/divide-intervals-into-minimum-number-of-groups/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

import heapq
from typing import List

class Solution:
    def minGroups(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        ends: List[int] = []
        for start, end in intervals:
            if ends and ends[0] < start:
                heapq.heappop(ends)
            heapq.heappush(ends, end)
        return len(ends)
