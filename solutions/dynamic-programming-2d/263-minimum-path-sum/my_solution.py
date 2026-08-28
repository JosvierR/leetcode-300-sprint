"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

from typing import List

class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        best = [0] * cols
        best[0] = grid[0][0]
        for c in range(1, cols):
            best[c] = best[c - 1] + grid[0][c]
        for r in range(1, rows):
            best[0] += grid[r][0]
            for c in range(1, cols):
                best[c] = grid[r][c] + min(best[c], best[c - 1])
        return best[-1]
