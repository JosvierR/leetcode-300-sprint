"""
Sprint Problem: 285
Problem: Detect Squares
Pattern: Bit Manipulation / Math / Geometry
Difficulty: Medium
LeetCode: https://leetcode.com/problems/detect-squares/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import Dict, List, Tuple

class DetectSquares:
    def __init__(self) -> None:
        self.counts: Dict[Tuple[int, int], int] = {}

    def add(self, point: List[int]) -> None:
        key = (point[0], point[1])
        self.counts[key] = self.counts.get(key, 0) + 1

    def count(self, point: List[int]) -> int:
        query_x, query_y = point
        total = 0
        for (x, y), freq in self.counts.items():
            if x == query_x or y == query_y:
                continue
            if abs(x - query_x) != abs(y - query_y):
                continue
            total += (
                freq
                * self.counts.get((x, query_y), 0)
                * self.counts.get((query_x, y), 0)
            )
        return total
