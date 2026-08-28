"""
Sprint Problem: 273
Problem: Reverse Bits
Pattern: Bit Manipulation / Math / Geometry
Difficulty: Easy
LeetCode: https://leetcode.com/problems/reverse-bits/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def reverseBits(self, n: int) -> int:
        reversed_n = 0
        for _ in range(32):
            reversed_n = (reversed_n << 1) | (n & 1)
            n >>= 1
        return reversed_n
