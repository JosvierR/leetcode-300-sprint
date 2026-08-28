"""
Sprint Problem: 188
Problem: All Paths From Source to Target
Pattern: Graphs
Difficulty: Medium
LeetCode: https://leetcode.com/problems/all-paths-from-source-to-target/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def allPathsSourceTarget(self, graph: List[List[int]]) -> List[List[int]]:
        target = len(graph) - 1
        result: List[List[int]] = []
        path: List[int] = [0]

        def dfs(node: int) -> None:
            if node == target:
                result.append(path.copy())
                return
            for nxt in graph[node]:
                path.append(nxt)
                dfs(nxt)
                path.pop()

        dfs(0)
        return result
