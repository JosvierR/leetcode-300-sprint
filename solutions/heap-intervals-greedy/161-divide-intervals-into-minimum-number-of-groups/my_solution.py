"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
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
