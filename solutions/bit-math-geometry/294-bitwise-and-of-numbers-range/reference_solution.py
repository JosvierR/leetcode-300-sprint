"""
Sprint Problem: 294
Problem: Bitwise AND of Numbers Range
Pattern: Bit Manipulation / Math / Geometry
Difficulty: Medium
LeetCode: https://leetcode.com/problems/bitwise-and-of-numbers-range/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def rangeBitwiseAnd(self, left: int, right: int) -> int:
        shift = 0
        while left != right:
            left >>= 1
            right >>= 1
            shift += 1
        return left << shift
