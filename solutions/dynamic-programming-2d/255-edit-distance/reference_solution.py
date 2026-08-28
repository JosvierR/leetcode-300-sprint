"""
Sprint Problem: 255
Problem: Edit Distance
Pattern: 2-D Dynamic Programming
Difficulty: Medium
LeetCode: https://leetcode.com/problems/edit-distance/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m = len(word1)
        n = len(word2)
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(m + 1):
            dp[i][0] = i
        for j in range(n + 1):
            dp[0][j] = j
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if word1[i - 1] == word2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1]
                else:
                    delete_cost = dp[i - 1][j]
                    insert_cost = dp[i][j - 1]
                    replace_cost = dp[i - 1][j - 1]
                    dp[i][j] = 1 + min(delete_cost, insert_cost, replace_cost)
        return dp[m][n]
