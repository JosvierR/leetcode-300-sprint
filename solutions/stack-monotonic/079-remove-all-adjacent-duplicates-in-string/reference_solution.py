"""
Sprint Problem: 079
Problem: Remove All Adjacent Duplicates In String
Pattern: Stack & Monotonic Stack
Difficulty: Easy
LeetCode: https://leetcode.com/problems/remove-all-adjacent-duplicates-in-string/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def removeDuplicates(self, s: str) -> str:
        stack = []
        for char in s:
            if stack and stack[-1] == char:
                stack.pop()
            else:
                stack.append(char)
        return "".join(stack)
