"""
Sprint Problem: 228
Problem: House Robber
Pattern: 1-D Dynamic Programming
Difficulty: Medium
LeetCode: https://leetcode.com/problems/house-robber/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def rob(self, nums: List[int]) -> int:
        prev2, prev1 = 0, 0
        for value in nums:
            prev2, prev1 = prev1, max(prev1, prev2 + value)
        return prev1
