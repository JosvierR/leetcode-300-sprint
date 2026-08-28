"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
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
