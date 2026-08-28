"""
Sprint Problem: 287
Problem: Ugly Number
Pattern: Bit Manipulation / Math / Geometry
Difficulty: Easy
LeetCode: https://leetcode.com/problems/ugly-number/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def isUgly(self, n: int) -> bool:
        if n <= 0:
            return False
        for prime in (2, 3, 5):
            while n % prime == 0:
                n //= prime
        return n == 1
