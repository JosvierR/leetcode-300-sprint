"""
Sprint Problem: 297
Problem: Fraction to Recurring Decimal
Pattern: Bit Manipulation / Math / Geometry
Difficulty: Medium
LeetCode: https://leetcode.com/problems/fraction-to-recurring-decimal/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def fractionToDecimal(self, numerator: int, denominator: int) -> str:
        if numerator == 0:
            return "0"
        parts: list[str] = []
        if (numerator < 0) != (denominator < 0):
            parts.append("-")
        n = abs(numerator)
        d = abs(denominator)
        parts.append(str(n // d))
        remainder = n % d
        if remainder == 0:
            return "".join(parts)
        parts.append(".")
        seen: dict[int, int] = {}
        while remainder:
            if remainder in seen:
                idx = seen[remainder]
                parts.insert(idx, "(")
                parts.append(")")
                break
            seen[remainder] = len(parts)
            remainder *= 10
            parts.append(str(remainder // d))
            remainder %= d
        return "".join(parts)
