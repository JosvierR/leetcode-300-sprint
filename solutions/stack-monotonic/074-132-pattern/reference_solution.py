"""
Sprint Problem: 074
Problem: 132 Pattern
Pattern: Stack & Monotonic Stack
Difficulty: Medium
LeetCode: https://leetcode.com/problems/132-pattern/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def find132pattern(self, nums: List[int]) -> bool:
        stack: List[int] = []
        third = float("-inf")
        for value in reversed(nums):
            if value < third:
                return True
            while stack and stack[-1] < value:
                third = stack.pop()
            stack.append(value)
        return False
