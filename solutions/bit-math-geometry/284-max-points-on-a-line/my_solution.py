"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

from typing import Dict, List, Tuple

class Solution:
    def maxPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        if n <= 2:
            return n

        def gcd(a: int, b: int) -> int:
            a, b = abs(a), abs(b)
            while b:
                a, b = b, a % b
            return a

        best = 1
        for i in range(n):
            slopes: Dict[Tuple[int, int], int] = {}
            duplicates = 0
            local_max = 0
            origin_x, origin_y = points[i]
            for j in range(i + 1, n):
                dx = points[j][0] - origin_x
                dy = points[j][1] - origin_y
                if dx == 0 and dy == 0:
                    duplicates += 1
                    continue
                g = gcd(dx, dy)
                dx //= g
                dy //= g
                if dx < 0 or (dx == 0 and dy < 0):
                    dx = -dx
                    dy = -dy
                key = (dx, dy)
                slopes[key] = slopes.get(key, 0) + 1
                local_max = max(local_max, slopes[key])
            best = max(best, local_max + duplicates + 1)
        return best
