"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

class Solution:
    def judgeSquareSum(self, c: int) -> bool:
        lo = 0
        hi = int(c**0.5)
        while lo <= hi:
            total = lo * lo + hi * hi
            if total == c:
                return True
            if total < c:
                lo += 1
            else:
                hi -= 1
        return False
