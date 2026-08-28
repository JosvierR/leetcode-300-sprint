"""
Sprint Problem: 194
Problem: Is Graph Bipartite?
Pattern: Graphs
Difficulty: Medium
LeetCode: https://leetcode.com/problems/is-graph-bipartite/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from collections import deque
from typing import List

class Solution:
    def isBipartite(self, graph: List[List[int]]) -> bool:
        n = len(graph)
        color = [0] * n
        for start in range(n):
            if color[start] != 0:
                continue
            color[start] = 1
            queue: deque[int] = deque([start])
            while queue:
                node = queue.popleft()
                for nei in graph[node]:
                    if color[nei] == 0:
                        color[nei] = -color[node]
                        queue.append(nei)
                    elif color[nei] == color[node]:
                        return False
        return True
