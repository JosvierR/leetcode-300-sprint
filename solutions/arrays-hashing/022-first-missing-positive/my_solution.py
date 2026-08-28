"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

from typing import List

class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        n = len(nums)
        for i, value in enumerate(nums):
            if value <= 0 or value > n:
                nums[i] = n + 1
        for value in nums:
            index = abs(value) - 1
            if 0 <= index < n:
                nums[index] = -abs(nums[index])
        for i, value in enumerate(nums):
            if value > 0:
                return i + 1
        return n + 1
