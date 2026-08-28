"""
Sprint Problem: 226
Problem: Climbing Stairs
Pattern: 1-D Dynamic Programming
Difficulty: Easy
LeetCode: https://leetcode.com/problems/climbing-stairs/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n
        prev2, prev1 = 1, 2
        for _ in range(3, n + 1):
            prev2, prev1 = prev1, prev1 + prev2
        return prev1
