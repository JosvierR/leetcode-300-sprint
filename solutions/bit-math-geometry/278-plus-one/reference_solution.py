"""
Sprint Problem: 278
Problem: Plus One
Pattern: Bit Manipulation / Math / Geometry
Difficulty: Easy
LeetCode: https://leetcode.com/problems/plus-one/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        for i in range(len(digits) - 1, -1, -1):
            if digits[i] < 9:
                digits[i] += 1
                return digits
            digits[i] = 0
        return [1] + digits
