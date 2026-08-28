"""
Sprint Problem: 029
Problem: Remove Element
Pattern: Arrays & Hashing
Difficulty: Easy
LeetCode: https://leetcode.com/problems/remove-element/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        write = 0
        for value in nums:
            if value != val:
                nums[write] = value
                write += 1
        return write
