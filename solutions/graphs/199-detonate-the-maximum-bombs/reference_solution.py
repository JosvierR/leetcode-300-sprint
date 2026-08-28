"""
Sprint Problem: 199
Problem: Detonate the Maximum Bombs
Pattern: Graphs
Difficulty: Medium
LeetCode: https://leetcode.com/problems/detonate-the-maximum-bombs/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List, Set

class Solution:
    def maximumDetonation(self, bombs: List[List[int]]) -> int:
        n = len(bombs)
        graph: List[List[int]] = [[] for _ in range(n)]
        for i in range(n):
            x1, y1, r1 = bombs[i]
            reach = r1 * r1
            for j in range(n):
                if i == j:
                    continue
                x2, y2, _ = bombs[j]
                dx = x1 - x2
                dy = y1 - y2
                if dx * dx + dy * dy <= reach:
                    graph[i].append(j)

        def flood(start: int) -> int:
            seen: Set[int] = {start}
            stack = [start]
            while stack:
                node = stack.pop()
                for nei in graph[node]:
                    if nei not in seen:
                        seen.add(nei)
                        stack.append(nei)
            return len(seen)

        return max(flood(i) for i in range(n))
