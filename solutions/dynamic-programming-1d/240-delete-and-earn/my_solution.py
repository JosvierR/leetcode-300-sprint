"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

from typing import List

class Solution:
    def deleteAndEarn(self, nums: List[int]) -> int:
        max_val = max(nums)
        points = [0] * (max_val + 1)
        for value in nums:
            points[value] += value
        prev2, prev1 = 0, 0
        for earn in points:
            prev2, prev1 = prev1, max(prev1, prev2 + earn)
        return prev1
