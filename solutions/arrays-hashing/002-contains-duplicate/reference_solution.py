"""
Sprint Problem: 002
Problem: Contains Duplicate
Pattern: Arrays & Hashing
Difficulty: Easy
LeetCode: https://leetcode.com/problems/contains-duplicate/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        seen: set[int] = set()
        for value in nums:
            if value in seen:
                return True
            seen.add(value)
        return False
