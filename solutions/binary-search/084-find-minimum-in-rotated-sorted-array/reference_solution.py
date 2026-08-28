"""
Sprint Problem: 084
Problem: Find Minimum in Rotated Sorted Array
Pattern: Binary Search
Difficulty: Medium
LeetCode: https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def findMin(self, nums: List[int]) -> int:
        lo, hi = 0, len(nums) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] > nums[hi]:
                lo = mid + 1
            else:
                hi = mid
        return nums[lo]
