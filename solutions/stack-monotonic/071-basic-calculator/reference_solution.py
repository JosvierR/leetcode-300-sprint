"""
Sprint Problem: 071
Problem: Basic Calculator
Pattern: Stack & Monotonic Stack
Difficulty: Hard
LeetCode: https://leetcode.com/problems/basic-calculator/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def calculate(self, s: str) -> int:
        stack: List[int] = []
        result = 0
        sign = 1
        num = 0
        for char in s:
            if char.isdigit():
                num = num * 10 + int(char)
            elif char in "+-":
                result += sign * num
                num = 0
                sign = 1 if char == "+" else -1
            elif char == "(":
                stack.append(result)
                stack.append(sign)
                result = 0
                sign = 1
                num = 0
            elif char == ")":
                result += sign * num
                num = 0
                result *= stack.pop()
                result += stack.pop()
        result += sign * num
        return result
