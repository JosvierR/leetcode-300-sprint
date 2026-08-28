"""
Sprint Problem: 093
Problem: Split Array Largest Sum
Pattern: Binary Search
Difficulty: Hard
LeetCode: https://leetcode.com/problems/split-array-largest-sum/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        def can_split(limit: int) -> bool:
            pieces = 1
            running = 0
            for value in nums:
                if running + value > limit:
                    pieces += 1
                    running = 0
                running += value
            return pieces <= k

        lo, hi = max(nums), sum(nums)
        while lo < hi:
            mid = (lo + hi) // 2
            if can_split(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
