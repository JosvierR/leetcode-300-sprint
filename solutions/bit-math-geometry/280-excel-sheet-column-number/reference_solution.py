"""
Sprint Problem: 280
Problem: Excel Sheet Column Number
Pattern: Bit Manipulation / Math / Geometry
Difficulty: Easy
LeetCode: https://leetcode.com/problems/excel-sheet-column-number/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def titleToNumber(self, columnTitle: str) -> int:
        number = 0
        for ch in columnTitle:
            number = number * 26 + (ord(ch) - ord("A") + 1)
        return number
