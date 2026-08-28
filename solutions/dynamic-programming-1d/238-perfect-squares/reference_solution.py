"""
Sprint Problem: 238
Problem: Perfect Squares
Pattern: 1-D Dynamic Programming
Difficulty: Medium
LeetCode: https://leetcode.com/problems/perfect-squares/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def numSquares(self, n: int) -> int:
        dp = [0] + [n] * n
        for total in range(1, n + 1):
            k = 1
            while k * k <= total:
                square = k * k
                dp[total] = min(dp[total], dp[total - square] + 1)
                k += 1
        return dp[n]
