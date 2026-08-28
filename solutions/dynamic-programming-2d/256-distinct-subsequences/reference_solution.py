"""
Sprint Problem: 256
Problem: Distinct Subsequences
Pattern: 2-D Dynamic Programming
Difficulty: Hard
LeetCode: https://leetcode.com/problems/distinct-subsequences/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        n = len(t)
        ways = [0] * (n + 1)
        ways[0] = 1
        for char in s:
            for j in range(n, 0, -1):
                if char == t[j - 1]:
                    ways[j] += ways[j - 1]
        return ways[n]
