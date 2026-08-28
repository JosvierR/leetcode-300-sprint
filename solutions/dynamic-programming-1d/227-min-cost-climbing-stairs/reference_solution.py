"""
Sprint Problem: 227
Problem: Min Cost Climbing Stairs
Pattern: 1-D Dynamic Programming
Difficulty: Easy
LeetCode: https://leetcode.com/problems/min-cost-climbing-stairs/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        prev2, prev1 = 0, 0
        for i in range(2, n + 1):
            curr = min(prev1 + cost[i - 1], prev2 + cost[i - 2])
            prev2, prev1 = prev1, curr
        return prev1
