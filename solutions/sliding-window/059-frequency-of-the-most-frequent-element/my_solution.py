"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

from typing import List

class Solution:
    def maxFrequency(self, nums: List[int], k: int) -> int:
        nums.sort()
        left = 0
        total = 0
        best = 1
        for right, value in enumerate(nums):
            total += value
            width = right - left + 1
            while value * width - total > k:
                total -= nums[left]
                left += 1
                width = right - left + 1
            best = max(best, width)
        return best
