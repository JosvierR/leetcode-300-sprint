"""
Sprint Problem: 091
Problem: Find First and Last Position of Element in Sorted Array
Pattern: Binary Search
Difficulty: Medium
LeetCode: https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        def lower_bound(value: int) -> int:
            lo, hi = 0, len(nums)
            while lo < hi:
                mid = (lo + hi) // 2
                if nums[mid] >= value:
                    hi = mid
                else:
                    lo = mid + 1
            return lo

        left = lower_bound(target)
        if left == len(nums) or nums[left] != target:
            return [-1, -1]
        right = lower_bound(target + 1) - 1
        return [left, right]
