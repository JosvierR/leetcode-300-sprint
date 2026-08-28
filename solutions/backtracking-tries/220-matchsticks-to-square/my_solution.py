"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

from typing import List

class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        total = sum(matchsticks)
        if total == 0 or total % 4 != 0:
            return False
        side = total // 4
        matchsticks.sort(reverse=True)
        if matchsticks[0] > side:
            return False
        n = len(matchsticks)
        used = [False] * n

        def dfs(start: int, sides_left: int, remain: int) -> bool:
            if sides_left == 0:
                return True
            if remain == 0:
                return dfs(0, sides_left - 1, side)
            for i in range(start, n):
                if used[i] or matchsticks[i] > remain:
                    continue
                if i > 0 and matchsticks[i] == matchsticks[i - 1] and not used[i - 1]:
                    continue
                used[i] = True
                if dfs(i + 1, sides_left, remain - matchsticks[i]):
                    return True
                used[i] = False
                if remain == side:
                    return False
            return False

        return dfs(0, 4, side)
