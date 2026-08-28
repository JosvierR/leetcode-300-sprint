"""
Sprint Problem: 166
Problem: Hand of Straights
Pattern: Heap / Intervals / Greedy
Difficulty: Medium
LeetCode: https://leetcode.com/problems/hand-of-straights/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from collections import Counter
from typing import List

class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False
        count = Counter(hand)
        for start in sorted(count):
            need = count[start]
            if need == 0:
                continue
            for value in range(start, start + groupSize):
                if count[value] < need:
                    return False
                count[value] -= need
        return True
