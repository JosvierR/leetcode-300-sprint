"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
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
