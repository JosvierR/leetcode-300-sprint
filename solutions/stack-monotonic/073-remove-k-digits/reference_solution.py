"""
Sprint Problem: 073
Problem: Remove K Digits
Pattern: Stack & Monotonic Stack
Difficulty: Medium
LeetCode: https://leetcode.com/problems/remove-k-digits/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        stack = []
        for digit in num:
            while k and stack and stack[-1] > digit:
                stack.pop()
                k -= 1
            stack.append(digit)
        if k:
            stack = stack[:-k]
        result = "".join(stack).lstrip("0")
        return result if result else "0"
