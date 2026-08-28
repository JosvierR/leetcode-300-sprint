"""
Sprint Problem: 257
Problem: Regular Expression Matching
Pattern: 2-D Dynamic Programming
Difficulty: Hard
LeetCode: https://leetcode.com/problems/regular-expression-matching/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m = len(s)
        n = len(p)
        dp = [[False] * (n + 1) for _ in range(m + 1)]
        dp[0][0] = True
        for j in range(2, n + 1):
            if p[j - 1] == "*":
                dp[0][j] = dp[0][j - 2]
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                token = p[j - 1]
                if token == "*":
                    dp[i][j] = dp[i][j - 2]
                    prev = p[j - 2]
                    if prev == s[i - 1] or prev == ".":
                        dp[i][j] = dp[i][j] or dp[i - 1][j]
                elif token == s[i - 1] or token == ".":
                    dp[i][j] = dp[i - 1][j - 1]
        return dp[m][n]
