"""
Sprint Problem: 281
Problem: Factorial Trailing Zeroes
Pattern: Bit Manipulation / Math / Geometry
Difficulty: Medium
LeetCode: https://leetcode.com/problems/factorial-trailing-zeroes/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def trailingZeroes(self, n: int) -> int:
        zeros = 0
        while n > 0:
            n //= 5
            zeros += n
        return zeros
