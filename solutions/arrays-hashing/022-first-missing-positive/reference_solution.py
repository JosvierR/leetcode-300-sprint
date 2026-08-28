"""
Sprint Problem: 022
Problem: First Missing Positive
Pattern: Arrays & Hashing
Difficulty: Hard
LeetCode: https://leetcode.com/problems/first-missing-positive/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        n = len(nums)
        for i, value in enumerate(nums):
            if value <= 0 or value > n:
                nums[i] = n + 1
        for value in nums:
            index = abs(value) - 1
            if 0 <= index < n:
                nums[index] = -abs(nums[index])
        for i, value in enumerate(nums):
            if value > 0:
                return i + 1
        return n + 1
