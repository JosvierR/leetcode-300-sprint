"""
Sprint Problem: 244
Problem: Solving Questions With Brainpower
Pattern: 1-D Dynamic Programming
Difficulty: Medium
LeetCode: https://leetcode.com/problems/solving-questions-with-brainpower/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def mostPoints(self, questions: List[List[int]]) -> int:
        n = len(questions)
        dp = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            points, brainpower = questions[i]
            nxt = min(n, i + brainpower + 1)
            take = points + dp[nxt]
            skip = dp[i + 1]
            dp[i] = max(take, skip)
        return dp[0]
