"""
Sprint Problem: 168
Problem: Merge Triplets to Form Target Triplet
Pattern: Heap / Intervals / Greedy
Difficulty: Medium
LeetCode: https://leetcode.com/problems/merge-triplets-to-form-target-triplet/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        got_x = got_y = got_z = False
        tx, ty, tz = target
        for x, y, z in triplets:
            if x > tx or y > ty or z > tz:
                continue
            if x == tx:
                got_x = True
            if y == ty:
                got_y = True
            if z == tz:
                got_z = True
        return got_x and got_y and got_z
