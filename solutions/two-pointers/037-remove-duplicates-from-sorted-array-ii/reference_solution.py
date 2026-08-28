"""
Sprint Problem: 037
Problem: Remove Duplicates from Sorted Array II
Pattern: Two Pointers
Difficulty: Medium
LeetCode: https://leetcode.com/problems/remove-duplicates-from-sorted-array-ii/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        write = 0
        for value in nums:
            if write < 2 or value != nums[write - 2]:
                nums[write] = value
                write += 1
        return write
