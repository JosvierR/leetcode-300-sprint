"""
Sprint Problem: 060
Problem: Longest Subarray of 1's After Deleting One Element
Pattern: Sliding Window
Difficulty: Medium
LeetCode: https://leetcode.com/problems/longest-subarray-of-1s-after-deleting-one-element/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        left = 0
        zeros = 0
        best = 0
        for right, value in enumerate(nums):
            if value == 0:
                zeros += 1
            while zeros > 1:
                if nums[left] == 0:
                    zeros -= 1
                left += 1
            best = max(best, right - left)
        return best
