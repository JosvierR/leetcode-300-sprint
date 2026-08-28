"""
Sprint Problem: 243
Problem: Maximum Sum Circular Subarray
Pattern: 1-D Dynamic Programming
Difficulty: Medium
LeetCode: https://leetcode.com/problems/maximum-sum-circular-subarray/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        total = 0
        max_ending = 0
        min_ending = 0
        best_max = nums[0]
        best_min = nums[0]
        for value in nums:
            total += value
            max_ending = max(value, max_ending + value)
            min_ending = min(value, min_ending + value)
            best_max = max(best_max, max_ending)
            best_min = min(best_min, min_ending)
        if best_max < 0:
            return best_max
        return max(best_max, total - best_min)
