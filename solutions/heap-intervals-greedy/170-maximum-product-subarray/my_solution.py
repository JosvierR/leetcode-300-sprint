"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

from typing import List

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        best = max_ending = min_ending = nums[0]
        for value in nums[1:]:
            candidates = (value, max_ending * value, min_ending * value)
            max_ending = max(candidates)
            min_ending = min(candidates)
            best = max(best, max_ending)
        return best
