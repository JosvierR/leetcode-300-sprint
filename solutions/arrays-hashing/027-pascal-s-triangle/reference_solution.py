"""
Sprint Problem: 027
Problem: Pascal's Triangle
Pattern: Arrays & Hashing
Difficulty: Easy
LeetCode: https://leetcode.com/problems/pascals-triangle/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        triangle: List[List[int]] = [[1]]
        for _ in range(numRows - 1):
            previous = triangle[-1]
            row = [1]
            for i in range(len(previous) - 1):
                row.append(previous[i] + previous[i + 1])
            row.append(1)
            triangle.append(row)
        return triangle
