"""
Sprint Problem: 184
Problem: Reconstruct Itinerary
Pattern: Graphs
Difficulty: Hard
LeetCode: https://leetcode.com/problems/reconstruct-itinerary/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

import heapq
from collections import defaultdict
from typing import List

class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        graph = defaultdict(list)
        for src, dst in tickets:
            heapq.heappush(graph[src], dst)

        route = []

        def dfs(airport: str) -> None:
            heap = graph[airport]
            while heap:
                nxt = heapq.heappop(heap)
                dfs(nxt)
            route.append(airport)

        dfs("JFK")
        route.reverse()
        return route
