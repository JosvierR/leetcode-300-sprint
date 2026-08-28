"""
Sprint Problem: 061
Problem: Valid Parentheses
Pattern: Stack & Monotonic Stack
Difficulty: Easy
LeetCode: https://leetcode.com/problems/valid-parentheses/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def isValid(self, s: str) -> bool:
        closing_to_opening = {")": "(", "]": "[", "}": "{"}
        stack = []
        for char in s:
            if char in closing_to_opening:
                if not stack or stack[-1] != closing_to_opening[char]:
                    return False
                stack.pop()
            else:
                stack.append(char)
        return not stack
