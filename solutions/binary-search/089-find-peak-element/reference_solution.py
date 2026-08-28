"""
Sprint Problem: 089
Problem: Find Peak Element
Pattern: Binary Search
Difficulty: Medium
LeetCode: https://leetcode.com/problems/find-peak-element/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        lo, hi = 0, len(nums) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] < nums[mid + 1]:
                lo = mid + 1
            else:
                hi = mid
        return lo
