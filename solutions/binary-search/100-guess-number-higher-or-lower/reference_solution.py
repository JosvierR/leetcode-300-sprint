"""
Sprint Problem: 100
Problem: Guess Number Higher or Lower
Pattern: Binary Search
Difficulty: Easy
LeetCode: https://leetcode.com/problems/guess-number-higher-or-lower/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

# The LeetCode runtime provides guess(num): -1 if pick is lower, 1 if higher, 0 if equal.

class Solution:
    def guessNumber(self, n: int) -> int:
        lo, hi = 1, n
        while lo <= hi:
            mid = (lo + hi) // 2
            result = guess(mid)
            if result == 0:
                return mid
            if result < 0:
                hi = mid - 1
            else:
                lo = mid + 1
        return lo
