"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

class Solution:
    def numSquares(self, n: int) -> int:
        dp = [0] + [n] * n
        for total in range(1, n + 1):
            k = 1
            while k * k <= total:
                square = k * k
                dp[total] = min(dp[total], dp[total - square] + 1)
                k += 1
        return dp[n]
