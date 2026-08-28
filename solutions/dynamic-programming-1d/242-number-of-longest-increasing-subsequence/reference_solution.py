"""
Sprint Problem: 242
Problem: Number of Longest Increasing Subsequence
Pattern: 1-D Dynamic Programming
Difficulty: Medium
LeetCode: https://leetcode.com/problems/number-of-longest-increasing-subsequence/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def findNumberOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        lengths = [1] * n
        counts = [1] * n
        for i in range(n):
            for j in range(i):
                if nums[j] < nums[i]:
                    candidate = lengths[j] + 1
                    if candidate > lengths[i]:
                        lengths[i] = candidate
                        counts[i] = counts[j]
                    elif candidate == lengths[i]:
                        counts[i] += counts[j]
        longest = max(lengths)
        return sum(
            count for length, count in zip(lengths, counts) if length == longest
        )
