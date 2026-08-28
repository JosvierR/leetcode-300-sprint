"""
Sprint Problem: 295
Problem: Sum of Two Squares
Pattern: Bit Manipulation / Math / Geometry
Difficulty: Medium
LeetCode: https://leetcode.com/problems/sum-of-square-numbers/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def judgeSquareSum(self, c: int) -> bool:
        lo = 0
        hi = int(c**0.5)
        while lo <= hi:
            total = lo * lo + hi * hi
            if total == c:
                return True
            if total < c:
                lo += 1
            else:
                hi -= 1
        return False
