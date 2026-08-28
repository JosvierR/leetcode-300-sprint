"""
Sprint Problem: 001
Problem: Two Sum
Pattern: Arrays & Hashing
Difficulty: Easy
LeetCode: https://leetcode.com/problems/two-sum/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen: dict[int, int] = {}
        for index, value in enumerate(nums):
            complement = target - value
            if complement in seen:
                return [seen[complement], index]
            seen[value] = index
        return []
