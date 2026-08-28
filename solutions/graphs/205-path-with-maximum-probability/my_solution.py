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
    def maxProbability(
        self,
        n: int,
        edges: List[List[int]],
        succProb: List[float],
        start_node: int,
        end_node: int,
    ) -> float:
        graph: List[List[tuple[int, float]]] = [[] for _ in range(n)]
        for (a, b), prob in zip(edges, succProb):
            graph[a].append((b, prob))
            graph[b].append((a, prob))
        best = [0.0] * n
        best[start_node] = 1.0
        heap = [(-1.0, start_node)]
        while heap:
            neg, node = heapq.heappop(heap)
            prob = -neg
            if node == end_node:
                return prob
            if prob < best[node]:
                continue
            for nei, edge_p in graph[node]:
                nxt = prob * edge_p
                if nxt > best[nei]:
                    best[nei] = nxt
                    heapq.heappush(heap, (-nxt, nei))
        return 0.0
