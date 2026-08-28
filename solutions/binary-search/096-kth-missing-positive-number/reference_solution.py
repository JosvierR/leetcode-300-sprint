"""
Sprint Problem: 096
Problem: Kth Missing Positive Number
Pattern: Binary Search
Difficulty: Easy
LeetCode: https://leetcode.com/problems/kth-missing-positive-number/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def findKthPositive(self, arr: List[int], k: int) -> int:
        lo, hi = 0, len(arr)
        while lo < hi:
            mid = (lo + hi) // 2
            missing = arr[mid] - mid - 1
            if missing >= k:
                hi = mid
            else:
                lo = mid + 1
        return lo + k
