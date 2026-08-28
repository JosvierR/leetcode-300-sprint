"""
Sprint Problem: 052
Problem: Maximum Average Subarray I
Pattern: Sliding Window
Difficulty: Easy
LeetCode: https://leetcode.com/problems/maximum-average-subarray-i/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        window_sum = sum(nums[:k])
        best = window_sum
        for index in range(k, len(nums)):
            window_sum += nums[index] - nums[index - k]
            if window_sum > best:
                best = window_sum
        return best / k
