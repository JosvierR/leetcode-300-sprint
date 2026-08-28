"""
Sprint Problem: 083
Problem: Koko Eating Bananas
Pattern: Binary Search
Difficulty: Medium
LeetCode: https://leetcode.com/problems/koko-eating-bananas/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def hours_needed(speed: int) -> int:
            total = 0
            for pile in piles:
                total += (pile + speed - 1) // speed
            return total

        lo, hi = 1, max(piles)
        while lo < hi:
            mid = (lo + hi) // 2
            if hours_needed(mid) <= h:
                hi = mid
            else:
                lo = mid + 1
        return lo
