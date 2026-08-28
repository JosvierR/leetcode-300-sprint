"""
Sprint Problem: 263
Problem: Minimum Path Sum
Pattern: 2-D Dynamic Programming
Difficulty: Medium
LeetCode: https://leetcode.com/problems/minimum-path-sum/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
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
