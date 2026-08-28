"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

from collections import deque
from typing import List

class Solution:
    def shortestPathLength(self, graph: List[List[int]]) -> int:
        n = len(graph)
        full = (1 << n) - 1
        queue: deque[tuple[int, int, int]] = deque()
        seen = [[False] * (1 << n) for _ in range(n)]
        for i in range(n):
            mask = 1 << i
            queue.append((i, mask, 0))
            seen[i][mask] = True
        while queue:
            node, mask, dist = queue.popleft()
            if mask == full:
                return dist
            for nei in graph[node]:
                nxt_mask = mask | (1 << nei)
                if not seen[nei][nxt_mask]:
                    seen[nei][nxt_mask] = True
                    queue.append((nei, nxt_mask, dist + 1))
        return 0
