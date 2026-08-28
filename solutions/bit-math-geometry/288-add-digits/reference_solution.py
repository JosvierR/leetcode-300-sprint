"""
Sprint Problem: 288
Problem: Add Digits
Pattern: Bit Manipulation / Math / Geometry
Difficulty: Easy
LeetCode: https://leetcode.com/problems/add-digits/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def addDigits(self, num: int) -> int:
        if num == 0:
            return 0
        return 1 + (num - 1) % 9
