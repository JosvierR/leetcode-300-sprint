"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

from typing import List

class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        left = 0
        total = 0
        best = len(nums) + 1
        for right, value in enumerate(nums):
            total += value
            while total >= target:
                width = right - left + 1
                if width < best:
                    best = width
                total -= nums[left]
                left += 1
            # after the while, total < target: the window is invalid / too small
        if best == len(nums) + 1:
            return 0
        return best
