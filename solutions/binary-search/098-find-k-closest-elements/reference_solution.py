"""
Sprint Problem: 098
Problem: Find K Closest Elements
Pattern: Binary Search
Difficulty: Medium
LeetCode: https://leetcode.com/problems/find-k-closest-elements/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        lo, hi = 0, len(arr) - k
        while lo < hi:
            mid = (lo + hi) // 2
            if x - arr[mid] > arr[mid + k] - x:
                lo = mid + 1
            else:
                hi = mid
        return arr[lo : lo + k]
