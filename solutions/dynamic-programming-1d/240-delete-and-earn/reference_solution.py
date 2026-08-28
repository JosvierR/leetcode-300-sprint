"""
Sprint Problem: 240
Problem: Delete and Earn
Pattern: 1-D Dynamic Programming
Difficulty: Medium
LeetCode: https://leetcode.com/problems/delete-and-earn/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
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
