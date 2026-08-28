"""
Sprint Problem: 248
Problem: Best Time to Buy and Sell Stock III
Pattern: 1-D Dynamic Programming
Difficulty: Hard
LeetCode: https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iii/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy1 = buy2 = -10**18
        sell1 = sell2 = 0
        for price in prices:
            buy1 = max(buy1, -price)
            sell1 = max(sell1, buy1 + price)
            buy2 = max(buy2, sell1 - price)
            sell2 = max(sell2, buy2 + price)
        return sell2
