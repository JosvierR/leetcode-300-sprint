"""
Sprint Problem: 008
Problem: Longest Consecutive Sequence
Pattern: Arrays & Hashing
Difficulty: Medium
LeetCode: https://leetcode.com/problems/longest-consecutive-sequence/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        values = set(nums)
        longest = 0
        for num in values:
            if num - 1 in values:
                continue
            length = 1
            while num + length in values:
                length += 1
            longest = max(longest, length)
        return longest
