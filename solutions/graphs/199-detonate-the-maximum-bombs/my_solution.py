"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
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
