"""
Sprint Problem: 266
Problem: Longest Increasing Path in a Matrix
Pattern: 2-D Dynamic Programming
Difficulty: Hard
LeetCode: https://leetcode.com/problems/longest-increasing-path-in-a-matrix/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        rows = len(matrix)
        cols = len(matrix[0])
        memo = [[0] * cols for _ in range(rows)]
        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))

        def dfs(row: int, col: int) -> int:
            if memo[row][col] != 0:
                return memo[row][col]
            longest = 1
            here = matrix[row][col]
            for d_row, d_col in directions:
                next_row = row + d_row
                next_col = col + d_col
                if (
                    0 <= next_row < rows
                    and 0 <= next_col < cols
                    and matrix[next_row][next_col] > here
                ):
                    candidate = 1 + dfs(next_row, next_col)
                    if candidate > longest:
                        longest = candidate
            memo[row][col] = longest
            return longest

        answer = 1
        for r in range(rows):
            for c in range(cols):
                length = dfs(r, c)
                if length > answer:
                    answer = length
        return answer
