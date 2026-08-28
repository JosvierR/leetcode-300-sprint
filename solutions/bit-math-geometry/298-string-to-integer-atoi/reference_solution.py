"""
Sprint Problem: 298
Problem: String to Integer atoi
Pattern: Bit Manipulation / Math / Geometry
Difficulty: Medium
LeetCode: https://leetcode.com/problems/string-to-integer-atoi/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def myAtoi(self, s: str) -> int:
        int_max = 2**31 - 1
        int_min = -(2**31)
        i = 0
        n = len(s)
        while i < n and s[i] == " ":
            i += 1
        if i == n:
            return 0
        sign = 1
        if s[i] in "+-":
            if s[i] == "-":
                sign = -1
            i += 1
        value = 0
        while i < n and s[i].isdigit():
            value = value * 10 + (ord(s[i]) - ord("0"))
            i += 1
        value *= sign
        if value < int_min:
            return int_min
        if value > int_max:
            return int_max
        return value
