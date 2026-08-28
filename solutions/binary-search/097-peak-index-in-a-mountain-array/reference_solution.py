"""
Sprint Problem: 097
Problem: Peak Index in a Mountain Array
Pattern: Binary Search
Difficulty: Medium
LeetCode: https://leetcode.com/problems/peak-index-in-a-mountain-array/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def peakIndexInMountainArray(self, arr: List[int]) -> int:
        lo, hi = 0, len(arr) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if arr[mid] < arr[mid + 1]:
                lo = mid + 1
            else:
                hi = mid
        return lo
