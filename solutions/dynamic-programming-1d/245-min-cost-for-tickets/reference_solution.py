"""
Sprint Problem: 245
Problem: Min Cost For Tickets
Pattern: 1-D Dynamic Programming
Difficulty: Medium
LeetCode: https://leetcode.com/problems/minimum-cost-for-tickets/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def mincostTickets(self, days: List[int], costs: List[int]) -> int:
        travel = set(days)
        last = days[-1]
        dp = [0] * (last + 1)
        for day in range(1, last + 1):
            if day not in travel:
                dp[day] = dp[day - 1]
            else:
                dp[day] = min(
                    dp[max(0, day - 1)] + costs[0],
                    dp[max(0, day - 7)] + costs[1],
                    dp[max(0, day - 30)] + costs[2],
                )
        return dp[last]
