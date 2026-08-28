"""
Sprint Problem: 264
Problem: Dungeon Game
Pattern: 2-D Dynamic Programming
Difficulty: Hard
LeetCode: https://leetcode.com/problems/dungeon-game/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def calculateMinimumHP(self, dungeon: List[List[int]]) -> int:
        rows = len(dungeon)
        cols = len(dungeon[0])
        inf = 10**9
        need = [inf] * (cols + 1)
        need[cols - 1] = 1
        for r in range(rows - 1, -1, -1):
            for c in range(cols - 1, -1, -1):
                required = min(need[c], need[c + 1]) - dungeon[r][c]
                if required < 1:
                    required = 1
                need[c] = required
        return need[0]
