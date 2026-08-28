"""
Sprint Problem: 055
Problem: Max Consecutive Ones III
Pattern: Sliding Window
Difficulty: Medium
LeetCode: https://leetcode.com/problems/max-consecutive-ones-iii/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        left = 0
        zeros = 0
        best = 0
        for right, value in enumerate(nums):
            if value == 0:
                zeros += 1
            while zeros > k:
                if nums[left] == 0:
                    zeros -= 1
                left += 1
            best = max(best, right - left + 1)
        return best
