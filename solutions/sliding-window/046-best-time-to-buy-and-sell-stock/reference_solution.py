"""
Sprint Problem: 046
Problem: Best Time to Buy and Sell Stock
Pattern: Sliding Window
Difficulty: Easy
LeetCode: https://leetcode.com/problems/best-time-to-buy-and-sell-stock/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = prices[0]
        best = 0
        for price in prices:
            if price < min_price:
                min_price = price
            profit = price - min_price
            if profit > best:
                best = profit
        return best
