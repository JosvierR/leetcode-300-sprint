"""
Sprint Problem: 246
Problem: Best Time to Buy and Sell Stock with Cooldown
Pattern: 1-D Dynamic Programming
Difficulty: Medium
LeetCode: https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        hold = -10**18
        sold = 0
        rest = 0
        for price in prices:
            prev_hold, prev_sold, prev_rest = hold, sold, rest
            hold = max(prev_hold, prev_rest - price)
            sold = prev_hold + price
            rest = max(prev_rest, prev_sold)
        return max(sold, rest)
