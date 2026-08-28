"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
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
