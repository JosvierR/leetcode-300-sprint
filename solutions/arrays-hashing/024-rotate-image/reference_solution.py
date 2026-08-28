"""
Sprint Problem: 024
Problem: Rotate Image
Pattern: Arrays & Hashing
Difficulty: Medium
LeetCode: https://leetcode.com/problems/rotate-image/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        for i in range(n):
            for j in range(i + 1, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        for row in matrix:
            row.reverse()
