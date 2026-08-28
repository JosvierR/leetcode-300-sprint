"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

class Solution:
    def hammingDistance(self, x: int, y: int) -> int:
        xor = x ^ y
        distance = 0
        while xor:
            xor &= xor - 1
            distance += 1
        return distance
