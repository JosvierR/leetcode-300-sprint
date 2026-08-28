"""
Sprint Problem: 059
Problem: Frequency of the Most Frequent Element
Pattern: Sliding Window
Difficulty: Medium
LeetCode: https://leetcode.com/problems/frequency-of-the-most-frequent-element/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def maxFrequency(self, nums: List[int], k: int) -> int:
        nums.sort()
        left = 0
        total = 0
        best = 1
        for right, value in enumerate(nums):
            total += value
            width = right - left + 1
            while value * width - total > k:
                total -= nums[left]
                left += 1
                width = right - left + 1
            best = max(best, width)
        return best
