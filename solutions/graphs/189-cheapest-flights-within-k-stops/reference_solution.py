"""
Sprint Problem: 189
Problem: Cheapest Flights Within K Stops
Pattern: Graphs
Difficulty: Medium
LeetCode: https://leetcode.com/problems/cheapest-flights-within-k-stops/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def findCheapestPrice(
        self,
        n: int,
        flights: List[List[int]],
        src: int,
        dst: int,
        k: int,
    ) -> int:
        inf = 10**18
        dist = [inf] * n
        dist[src] = 0
        for _ in range(k + 1):
            nxt = dist[:]
            for frm, to, price in flights:
                if dist[frm] + price < nxt[to]:
                    nxt[to] = dist[frm] + price
            dist = nxt
        return -1 if dist[dst] >= inf else dist[dst]
