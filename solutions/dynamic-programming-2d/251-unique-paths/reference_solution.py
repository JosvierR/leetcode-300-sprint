"""
Sprint Problem: 251
Problem: Unique Paths
Pattern: 2-D Dynamic Programming
Difficulty: Medium
LeetCode: https://leetcode.com/problems/unique-paths/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        ways = [1] * n
        for _ in range(1, m):
            for col in range(1, n):
                ways[col] += ways[col - 1]
        return ways[-1]
