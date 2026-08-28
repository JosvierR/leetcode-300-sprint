"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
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
