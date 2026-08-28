"""
Sprint Problem: 181
Problem: Find Eventual Safe States
Pattern: Graphs
Difficulty: Medium
LeetCode: https://leetcode.com/problems/find-eventual-safe-states/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from collections import deque
from typing import List

class Solution:
    def eventualSafeNodes(self, graph: List[List[int]]) -> List[int]:
        n = len(graph)
        reverse = [[] for _ in range(n)]
        outdegree = [0] * n
        for u, neighbors in enumerate(graph):
            outdegree[u] = len(neighbors)
            for v in neighbors:
                reverse[v].append(u)

        queue = deque(i for i in range(n) if outdegree[i] == 0)
        safe = [False] * n
        while queue:
            node = queue.popleft()
            safe[node] = True
            for prev in reverse[node]:
                outdegree[prev] -= 1
                if outdegree[prev] == 0:
                    queue.append(prev)

        return [i for i in range(n) if safe[i]]
