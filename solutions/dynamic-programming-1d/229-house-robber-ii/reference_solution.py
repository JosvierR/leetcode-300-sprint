"""
Sprint Problem: 229
Problem: House Robber II
Pattern: 1-D Dynamic Programming
Difficulty: Medium
LeetCode: https://leetcode.com/problems/house-robber-ii/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        def rob_linear(houses: List[int]) -> int:
            prev2, prev1 = 0, 0
            for value in houses:
                prev2, prev1 = prev1, max(prev1, prev2 + value)
            return prev1

        return max(rob_linear(nums[:-1]), rob_linear(nums[1:]))
