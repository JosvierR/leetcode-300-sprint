"""
Sprint Problem: 036
Problem: Remove Duplicates from Sorted Array
Pattern: Two Pointers
Difficulty: Easy
LeetCode: https://leetcode.com/problems/remove-duplicates-from-sorted-array/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        if not nums:
            return 0
        write = 1
        for read in range(1, len(nums)):
            if nums[read] != nums[write - 1]:
                nums[write] = nums[read]
                write += 1
        return write
