"""
Sprint Problem: 162
Problem: Minimum Number of Arrows to Burst Balloons
Pattern: Heap / Intervals / Greedy
Difficulty: Medium
LeetCode: https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def findMinArrowShots(self, points: List[List[int]]) -> int:
        points.sort(key=lambda balloon: balloon[1])
        arrows = 0
        limit = float("-inf")
        for start, end in points:
            if start > limit:
                arrows += 1
                limit = end
        return arrows
