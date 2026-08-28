"""
Sprint Problem: 259
Problem: Burst Balloons
Pattern: 2-D Dynamic Programming
Difficulty: Hard
LeetCode: https://leetcode.com/problems/burst-balloons/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        balloons = [1] + nums + [1]
        size = len(balloons)
        dp = [[0] * size for _ in range(size)]
        for gap in range(2, size):
            for left in range(0, size - gap):
                right = left + gap
                for last in range(left + 1, right):
                    coins = balloons[left] * balloons[last] * balloons[right]
                    coins += dp[left][last] + dp[last][right]
                    if coins > dp[left][right]:
                        dp[left][right] = coins
        return dp[0][size - 1]
