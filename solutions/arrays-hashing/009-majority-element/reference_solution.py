"""
Sprint Problem: 009
Problem: Majority Element
Pattern: Arrays & Hashing
Difficulty: Easy
LeetCode: https://leetcode.com/problems/majority-element/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        candidate = 0
        count = 0
        for value in nums:
            if count == 0:
                candidate = value
            count += 1 if value == candidate else -1
        return candidate
