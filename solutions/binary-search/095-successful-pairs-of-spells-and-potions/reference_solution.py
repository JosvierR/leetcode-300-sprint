"""
Sprint Problem: 095
Problem: Successful Pairs of Spells and Potions
Pattern: Binary Search
Difficulty: Medium
LeetCode: https://leetcode.com/problems/successful-pairs-of-spells-and-potions/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def successfulPairs(
        self, spells: List[int], potions: List[int], success: int
    ) -> List[int]:
        potions.sort()
        potion_count = len(potions)
        pairs = []
        for spell in spells:
            lo, hi = 0, potion_count
            while lo < hi:
                mid = (lo + hi) // 2
                if spell * potions[mid] >= success:
                    hi = mid
                else:
                    lo = mid + 1
            pairs.append(potion_count - lo)
        return pairs
