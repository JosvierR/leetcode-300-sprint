"""
Sprint Problem: 201
Problem: Find if Path Exists in Graph
Pattern: Graphs
Difficulty: Easy
LeetCode: https://leetcode.com/problems/find-if-path-exists-in-graph/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def validPath(
        self,
        n: int,
        edges: List[List[int]],
        source: int,
        destination: int,
    ) -> bool:
        parent = list(range(n))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for a, b in edges:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb
        return find(source) == find(destination)
