"""
Sprint Problem: 170
Problem: Maximum Product Subarray
Pattern: Heap / Intervals / Greedy
Difficulty: Medium
LeetCode: https://leetcode.com/problems/maximum-product-subarray/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        best = max_ending = min_ending = nums[0]
        for value in nums[1:]:
            candidates = (value, max_ending * value, min_ending * value)
            max_ending = max(candidates)
            min_ending = min(candidates)
            best = max(best, max_ending)
        return best
