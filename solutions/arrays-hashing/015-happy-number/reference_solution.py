"""
Sprint Problem: 015
Problem: Happy Number
Pattern: Arrays & Hashing
Difficulty: Easy
LeetCode: https://leetcode.com/problems/happy-number/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def isHappy(self, n: int) -> bool:
        seen: set[int] = set()
        while n != 1 and n not in seen:
            seen.add(n)
            total = 0
            while n > 0:
                digit = n % 10
                total += digit * digit
                n //= 10
            n = total
        return n == 1
