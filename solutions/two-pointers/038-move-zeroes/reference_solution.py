"""
Sprint Problem: 038
Problem: Move Zeroes
Pattern: Two Pointers
Difficulty: Easy
LeetCode: https://leetcode.com/problems/move-zeroes/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        write = 0
        for read in range(len(nums)):
            if nums[read] != 0:
                nums[write] = nums[read]
                write += 1
        while write < len(nums):
            nums[write] = 0
            write += 1
