"""
Sprint Problem: 203
Problem: Critical Connections in a Network
Pattern: Graphs
Difficulty: Hard
LeetCode: https://leetcode.com/problems/critical-connections-in-a-network/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def criticalConnections(
        self, n: int, connections: List[List[int]]
    ) -> List[List[int]]:
        graph: List[List[int]] = [[] for _ in range(n)]
        for a, b in connections:
            graph[a].append(b)
            graph[b].append(a)
        disc = [-1] * n
        low = [-1] * n
        time = 0
        bridges: List[List[int]] = []

        def dfs(node: int, parent: int) -> None:
            nonlocal time
            disc[node] = low[node] = time
            time += 1
            for nei in graph[node]:
                if nei == parent:
                    continue
                if disc[nei] == -1:
                    dfs(nei, node)
                    low[node] = min(low[node], low[nei])
                    if low[nei] > disc[node]:
                        bridges.append([node, nei])
                else:
                    low[node] = min(low[node], disc[nei])

        dfs(0, -1)
        return bridges
