"""
Sprint Problem: 274
Problem: Sum of Two Integers
Pattern: Bit Manipulation / Math / Geometry
Difficulty: Medium
LeetCode: https://leetcode.com/problems/sum-of-two-integers/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def getSum(self, a: int, b: int) -> int:
        mask = 0xFFFFFFFF
        max_int = 0x7FFFFFFF
        a &= mask
        b &= mask
        while b:
            carry = ((a & b) << 1) & mask
            a = (a ^ b) & mask
            b = carry
        if a <= max_int:
            return a
        return ~(a ^ mask)
