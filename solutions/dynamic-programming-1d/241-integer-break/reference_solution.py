"""
Sprint Problem: 241
Problem: Integer Break
Pattern: 1-D Dynamic Programming
Difficulty: Medium
LeetCode: https://leetcode.com/problems/integer-break/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def integerBreak(self, n: int) -> int:
        dp = [0] * (n + 1)
        for total in range(2, n + 1):
            for left in range(1, total):
                right = total - left
                dp[total] = max(dp[total], left * right, left * dp[right])
        return dp[n]
