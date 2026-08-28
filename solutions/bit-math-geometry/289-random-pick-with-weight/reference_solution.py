"""
Sprint Problem: 289
Problem: Random Pick with Weight
Pattern: Bit Manipulation / Math / Geometry
Difficulty: Medium
LeetCode: https://leetcode.com/problems/random-pick-with-weight/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

import random
from typing import List

class Solution:
    def __init__(self, w: List[int]):
        self.prefix: List[int] = []
        running = 0
        for weight in w:
            running += weight
            self.prefix.append(running)
        self.total = running

    def pickIndex(self) -> int:
        target = random.randint(1, self.total)
        lo, hi = 0, len(self.prefix) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if self.prefix[mid] < target:
                lo = mid + 1
            else:
                hi = mid
        return lo
