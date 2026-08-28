"""
Sprint Problem: 092
Problem: Capacity To Ship Packages Within D Days
Pattern: Binary Search
Difficulty: Medium
LeetCode: https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        def can_ship(capacity: int) -> bool:
            used_days = 1
            load = 0
            for weight in weights:
                if load + weight > capacity:
                    used_days += 1
                    load = 0
                load += weight
            return used_days <= days

        lo, hi = max(weights), sum(weights)
        while lo < hi:
            mid = (lo + hi) // 2
            if can_ship(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
