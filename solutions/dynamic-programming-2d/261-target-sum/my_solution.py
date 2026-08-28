"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

from typing import List

class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        total = sum(nums)
        if abs(target) > total or (total + target) % 2 != 0:
            return 0
        subset = (total + target) // 2
        ways = [0] * (subset + 1)
        ways[0] = 1
        for num in nums:
            for cap in range(subset, num - 1, -1):
                ways[cap] += ways[cap - num]
        return ways[subset]
