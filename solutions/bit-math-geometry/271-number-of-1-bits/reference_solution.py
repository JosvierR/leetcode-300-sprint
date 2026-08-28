"""
Sprint Problem: 271
Problem: Number of 1 Bits
Pattern: Bit Manipulation / Math / Geometry
Difficulty: Easy
LeetCode: https://leetcode.com/problems/number-of-1-bits/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def hammingWeight(self, n: int) -> int:
        ones = 0
        while n:
            n &= n - 1
            ones += 1
        return ones
