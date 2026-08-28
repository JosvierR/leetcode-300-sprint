"""
Sprint Problem: 099
Problem: Sqrt(x)
Pattern: Binary Search
Difficulty: Easy
LeetCode: https://leetcode.com/problems/sqrtx/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def mySqrt(self, x: int) -> int:
        if x < 2:
            return x
        lo, hi = 1, x // 2
        while lo <= hi:
            mid = (lo + hi) // 2
            square = mid * mid
            if square == x:
                return mid
            if square < x:
                lo = mid + 1
            else:
                hi = mid - 1
        return hi
