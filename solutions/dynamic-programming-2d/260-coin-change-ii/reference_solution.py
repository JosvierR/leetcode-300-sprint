"""
Sprint Problem: 260
Problem: Coin Change II
Pattern: 2-D Dynamic Programming
Difficulty: Medium
LeetCode: https://leetcode.com/problems/coin-change-ii/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        ways = [0] * (amount + 1)
        ways[0] = 1
        for coin in coins:
            for cap in range(coin, amount + 1):
                ways[cap] += ways[cap - coin]
        return ways[amount]
