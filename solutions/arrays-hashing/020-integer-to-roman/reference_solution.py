"""
Sprint Problem: 020
Problem: Integer to Roman
Pattern: Arrays & Hashing
Difficulty: Medium
LeetCode: https://leetcode.com/problems/integer-to-roman/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def intToRoman(self, num: int) -> str:
        pairs = [
            (1000, "M"),
            (900, "CM"),
            (500, "D"),
            (400, "CD"),
            (100, "C"),
            (90, "XC"),
            (50, "L"),
            (40, "XL"),
            (10, "X"),
            (9, "IX"),
            (5, "V"),
            (4, "IV"),
            (1, "I"),
        ]
        parts: list[str] = []
        for value, symbol in pairs:
            count, num = divmod(num, value)
            if count:
                parts.append(symbol * count)
        return "".join(parts)
