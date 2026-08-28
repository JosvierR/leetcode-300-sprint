"""
Sprint Problem: 270
Problem: Profitable Schemes
Pattern: 2-D Dynamic Programming
Difficulty: Hard
LeetCode: https://leetcode.com/problems/profitable-schemes/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def profitableSchemes(self, n: int, minProfit: int, group: List[int], profit: List[int]) -> int:
        mod = 10**9 + 7
        schemes = [[0] * (minProfit + 1) for _ in range(n + 1)]
        schemes[0][0] = 1
        for members_needed, crime_profit in zip(group, profit):
            updated = [row[:] for row in schemes]
            for members in range(members_needed, n + 1):
                for prev_profit in range(minProfit + 1):
                    new_profit = prev_profit + crime_profit
                    if new_profit > minProfit:
                        new_profit = minProfit
                    add = schemes[members - members_needed][prev_profit]
                    updated[members][new_profit] = (updated[members][new_profit] + add) % mod
            schemes = updated
        total = 0
        for members in range(n + 1):
            total = (total + schemes[members][minProfit]) % mod
        return total
