"""
Sprint Problem: 239
Problem: Combination Sum IV
Pattern: 1-D Dynamic Programming
Difficulty: Medium
LeetCode: https://leetcode.com/problems/combination-sum-iv/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:
        dp = [0] * (target + 1)
        dp[0] = 1
        for total in range(1, target + 1):
            for value in nums:
                if value <= total:
                    dp[total] += dp[total - value]
        return dp[target]
