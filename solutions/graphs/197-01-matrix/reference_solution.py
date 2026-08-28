"""
Sprint Problem: 197
Problem: 01 Matrix
Pattern: Graphs
Difficulty: Medium
LeetCode: https://leetcode.com/problems/01-matrix/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from collections import deque
from typing import List

class Solution:
    def updateMatrix(self, mat: List[List[int]]) -> List[List[int]]:
        rows, cols = len(mat), len(mat[0])
        dist = [[0] * cols for _ in range(rows)]
        queue: deque[tuple[int, int]] = deque()
        seen = [[False] * cols for _ in range(rows)]
        for r in range(rows):
            for c in range(cols):
                if mat[r][c] == 0:
                    queue.append((r, c))
                    seen[r][c] = True
        dirs = ((1, 0), (-1, 0), (0, 1), (0, -1))
        while queue:
            r, c = queue.popleft()
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and not seen[nr][nc]:
                    seen[nr][nc] = True
                    dist[nr][nc] = dist[r][c] + 1
                    queue.append((nr, nc))
        return dist
