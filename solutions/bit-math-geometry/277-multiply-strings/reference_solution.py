"""
Sprint Problem: 277
Problem: Multiply Strings
Pattern: Bit Manipulation / Math / Geometry
Difficulty: Medium
LeetCode: https://leetcode.com/problems/multiply-strings/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == "0" or num2 == "0":
            return "0"
        m, n = len(num1), len(num2)
        digits = [0] * (m + n)
        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                product = (ord(num1[i]) - ord("0")) * (ord(num2[j]) - ord("0"))
                pos = i + j + 1
                total = digits[pos] + product
                digits[pos] = total % 10
                digits[pos - 1] += total // 10
        start = 0
        while start < len(digits) - 1 and digits[start] == 0:
            start += 1
        return "".join(str(d) for d in digits[start:])
