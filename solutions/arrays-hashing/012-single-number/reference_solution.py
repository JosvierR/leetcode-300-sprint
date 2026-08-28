"""
Sprint Problem: 012
Problem: Single Number
Pattern: Arrays & Hashing
Difficulty: Easy
LeetCode: https://leetcode.com/problems/single-number/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        xor = 0
        for value in nums:
            xor ^= value
        return xor
