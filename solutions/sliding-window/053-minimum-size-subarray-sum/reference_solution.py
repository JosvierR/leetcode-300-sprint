"""
Sprint Problem: 053
Problem: Minimum Size Subarray Sum
Pattern: Sliding Window
Difficulty: Medium
LeetCode: https://leetcode.com/problems/minimum-size-subarray-sum/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        left = 0
        total = 0
        best = len(nums) + 1
        for right, value in enumerate(nums):
            total += value
            while total >= target:
                width = right - left + 1
                if width < best:
                    best = width
                total -= nums[left]
                left += 1
            # after the while, total < target: the window is invalid / too small
        if best == len(nums) + 1:
            return 0
        return best
