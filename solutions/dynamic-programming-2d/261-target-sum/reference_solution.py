"""
Sprint Problem: 261
Problem: Target Sum
Pattern: 2-D Dynamic Programming
Difficulty: Medium
LeetCode: https://leetcode.com/problems/target-sum/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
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
