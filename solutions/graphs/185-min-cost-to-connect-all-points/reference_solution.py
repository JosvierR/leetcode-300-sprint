"""
Sprint Problem: 185
Problem: Min Cost to Connect All Points
Pattern: Graphs
Difficulty: Medium
LeetCode: https://leetcode.com/problems/min-cost-to-connect-all-points/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

import heapq
from typing import List

class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        visited = [False] * n
        heap = [(0, 0)]
        total = 0
        connected = 0

        while connected < n:
            cost, i = heapq.heappop(heap)
            if visited[i]:
                continue
            visited[i] = True
            total += cost
            connected += 1
            xi, yi = points[i]
            for j in range(n):
                if not visited[j]:
                    dist = abs(xi - points[j][0]) + abs(yi - points[j][1])
                    heapq.heappush(heap, (dist, j))
        return total
