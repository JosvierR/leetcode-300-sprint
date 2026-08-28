"""
Sprint Problem: 010
Problem: Missing Number
Pattern: Arrays & Hashing
Difficulty: Easy
LeetCode: https://leetcode.com/problems/missing-number/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        missing = len(nums)
        for index, value in enumerate(nums):
            missing ^= index ^ value
        return missing
