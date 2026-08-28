"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

from typing import List

class Solution:
    def stoneGame(self, piles: List[int]) -> bool:
        n = len(piles)
        dp = [[0] * n for _ in range(n)]
        for i in range(n):
            dp[i][i] = piles[i]
        for length in range(2, n + 1):
            for i in range(n - length + 1):
                j = i + length - 1
                take_left = piles[i] - dp[i + 1][j]
                take_right = piles[j] - dp[i][j - 1]
                dp[i][j] = take_left if take_left > take_right else take_right
        return dp[0][n - 1] > 0
