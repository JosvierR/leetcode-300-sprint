"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

class Solution:
    def trailingZeroes(self, n: int) -> int:
        zeros = 0
        while n > 0:
            n //= 5
            zeros += n
        return zeros
