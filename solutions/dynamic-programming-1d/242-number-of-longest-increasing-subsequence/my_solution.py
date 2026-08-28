"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

from typing import List

class Solution:
    def findNumberOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        lengths = [1] * n
        counts = [1] * n
        for i in range(n):
            for j in range(i):
                if nums[j] < nums[i]:
                    candidate = lengths[j] + 1
                    if candidate > lengths[i]:
                        lengths[i] = candidate
                        counts[i] = counts[j]
                    elif candidate == lengths[i]:
                        counts[i] += counts[j]
        longest = max(lengths)
        return sum(
            count for length, count in zip(lengths, counts) if length == longest
        )
