"""
Sprint Problem: 200
Problem: Path With Minimum Effort
Pattern: Graphs
Difficulty: Medium
LeetCode: https://leetcode.com/problems/path-with-minimum-effort/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

import heapq
from typing import List

class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        rows, cols = len(heights), len(heights[0])
        effort = [[10**18] * cols for _ in range(rows)]
        effort[0][0] = 0
        heap = [(0, 0, 0)]
        dirs = ((1, 0), (-1, 0), (0, 1), (0, -1))
        while heap:
            cur, r, c = heapq.heappop(heap)
            if r == rows - 1 and c == cols - 1:
                return cur
            if cur > effort[r][c]:
                continue
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols:
                    nxt = max(cur, abs(heights[nr][nc] - heights[r][c]))
                    if nxt < effort[nr][nc]:
                        effort[nr][nc] = nxt
                        heapq.heappush(heap, (nxt, nr, nc))
        return 0
