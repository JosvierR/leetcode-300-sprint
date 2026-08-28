"""
Sprint Problem: 186
Problem: Network Delay Time
Pattern: Graphs
Difficulty: Medium
LeetCode: https://leetcode.com/problems/network-delay-time/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

import heapq
from collections import defaultdict
from typing import List

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = defaultdict(list)
        for u, v, w in times:
            graph[u].append((v, w))

        dist = {k: 0}
        heap = [(0, k)]

        while heap:
            d, node = heapq.heappop(heap)
            if d > dist.get(node, float("inf")):
                continue
            for nei, w in graph[node]:
                nd = d + w
                if nd < dist.get(nei, float("inf")):
                    dist[nei] = nd
                    heapq.heappush(heap, (nd, nei))

        if len(dist) < n:
            return -1
        return max(dist.values())
