"""
Sprint Problem: 088
Problem: Search Insert Position
Pattern: Binary Search
Difficulty: Easy
LeetCode: https://leetcode.com/problems/search-insert-position/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        lo, hi = 0, len(nums)
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] >= target:
                hi = mid
            else:
                lo = mid + 1
        return lo
