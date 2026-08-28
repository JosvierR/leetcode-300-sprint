"""
Sprint Problem: 262
Problem: Triangle
Pattern: 2-D Dynamic Programming
Difficulty: Medium
LeetCode: https://leetcode.com/problems/triangle/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:
        best = triangle[-1][:]
        for row in range(len(triangle) - 2, -1, -1):
            for col in range(len(triangle[row])):
                best[col] = triangle[row][col] + min(best[col], best[col + 1])
        return best[0]
