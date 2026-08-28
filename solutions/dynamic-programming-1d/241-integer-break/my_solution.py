"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

class Solution:
    def integerBreak(self, n: int) -> int:
        dp = [0] * (n + 1)
        for total in range(2, n + 1):
            for left in range(1, total):
                right = total - left
                dp[total] = max(dp[total], left * right, left * dp[right])
        return dp[n]
