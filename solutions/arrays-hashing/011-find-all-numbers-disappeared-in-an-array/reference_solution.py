"""
Sprint Problem: 011
Problem: Find All Numbers Disappeared in an Array
Pattern: Arrays & Hashing
Difficulty: Easy
LeetCode: https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        for value in nums:
            index = abs(value) - 1
            if nums[index] > 0:
                nums[index] = -nums[index]
        disappeared: List[int] = []
        for index, value in enumerate(nums):
            if value > 0:
                disappeared.append(index + 1)
        return disappeared
