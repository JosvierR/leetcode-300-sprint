"""
Sprint Problem: 250
Problem: Fibonacci Number
Pattern: 1-D Dynamic Programming
Difficulty: Easy
LeetCode: https://leetcode.com/problems/fibonacci-number/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def fib(self, n: int) -> int:
        if n <= 1:
            return n
        prev2, prev1 = 0, 1
        for _ in range(2, n + 1):
            prev2, prev1 = prev1, prev1 + prev2
        return prev1
