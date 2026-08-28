"""
Sprint Problem: 094
Problem: Minimum Number of Days to Make m Bouquets
Pattern: Binary Search
Difficulty: Medium
LeetCode: https://leetcode.com/problems/minimum-number-of-days-to-make-m-bouquets/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def minDays(self, bloomDay: List[int], m: int, k: int) -> int:
        n = len(bloomDay)
        if m > n // k:
            return -1

        def can_make(day: int) -> bool:
            bouquets = 0
            adjacent = 0
            for bloom in bloomDay:
                if bloom <= day:
                    adjacent += 1
                    if adjacent == k:
                        bouquets += 1
                        adjacent = 0
                else:
                    adjacent = 0
            return bouquets >= m

        lo, hi = min(bloomDay), max(bloomDay)
        while lo < hi:
            mid = (lo + hi) // 2
            if can_make(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
