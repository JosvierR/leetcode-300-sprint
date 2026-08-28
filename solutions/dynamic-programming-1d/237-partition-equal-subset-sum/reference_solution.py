"""
Sprint Problem: 237
Problem: Partition Equal Subset Sum
Pattern: 1-D Dynamic Programming
Difficulty: Medium
LeetCode: https://leetcode.com/problems/partition-equal-subset-sum/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2:
            return False
        target = total // 2
        reachable = [False] * (target + 1)
        reachable[0] = True
        for value in nums:
            for amount in range(target, value - 1, -1):
                if reachable[amount - value]:
                    reachable[amount] = True
            if reachable[target]:
                return True
        return reachable[target]
