"""
Sprint Problem: 077
Problem: Online Stock Span
Pattern: Stack & Monotonic Stack
Difficulty: Medium
LeetCode: https://leetcode.com/problems/online-stock-span/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List, Tuple

class StockSpanner:
    def __init__(self):
        self.stack: List[Tuple[int, int]] = []

    def next(self, price: int) -> int:
        span = 1
        while self.stack and self.stack[-1][0] <= price:
            span += self.stack.pop()[1]
        self.stack.append((price, span))
        return span
