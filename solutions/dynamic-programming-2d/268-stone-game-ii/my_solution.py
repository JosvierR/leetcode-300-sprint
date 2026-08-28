"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

from typing import List

class Solution:
    def stoneGameII(self, piles: List[int]) -> int:
        n = len(piles)
        suffix = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            suffix[i] = suffix[i + 1] + piles[i]
        memo = [[-1] * (n + 1) for _ in range(n)]

        def best(index: int, m: int) -> int:
            if index >= n:
                return 0
            if 2 * m >= n - index:
                return suffix[index]
            if memo[index][m] != -1:
                return memo[index][m]
            opponent_best = suffix[index]
            for x in range(1, 2 * m + 1):
                take = best(index + x, m if m > x else x)
                if take < opponent_best:
                    opponent_best = take
            memo[index][m] = suffix[index] - opponent_best
            return memo[index][m]

        return best(0, 1)
