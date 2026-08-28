"""
Sprint Problem: 254
Problem: Best Time to Buy and Sell Stock with Transaction Fee
Pattern: 2-D Dynamic Programming
Difficulty: Medium
LeetCode: https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-transaction-fee/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def maxProfit(self, prices: List[int], fee: int) -> int:
        cash = 0
        hold = -prices[0]
        for price in prices[1:]:
            next_cash = max(cash, hold + price - fee)
            next_hold = max(hold, cash - price)
            cash, hold = next_cash, next_hold
        return cash
