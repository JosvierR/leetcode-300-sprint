"""
Sprint Problem: 296
Problem: Valid Number
Pattern: Bit Manipulation / Math / Geometry
Difficulty: Hard
LeetCode: https://leetcode.com/problems/valid-number/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def isNumber(self, s: str) -> bool:
        s = s.strip()
        if not s:
            return False
        seen_digit = False
        seen_dot = False
        seen_exp = False
        for i, ch in enumerate(s):
            if ch.isdigit():
                seen_digit = True
            elif ch in "+-":
                if i > 0 and s[i - 1] not in "eE":
                    return False
            elif ch == ".":
                if seen_dot or seen_exp:
                    return False
                seen_dot = True
            elif ch in "eE":
                if seen_exp or not seen_digit:
                    return False
                seen_exp = True
                seen_digit = False
            else:
                return False
        return seen_digit
