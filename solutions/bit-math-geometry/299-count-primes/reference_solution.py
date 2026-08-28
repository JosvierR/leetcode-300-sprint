"""
Sprint Problem: 299
Problem: Count Primes
Pattern: Bit Manipulation / Math / Geometry
Difficulty: Medium
LeetCode: https://leetcode.com/problems/count-primes/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def countPrimes(self, n: int) -> int:
        if n <= 2:
            return 0
        is_prime = [True] * n
        is_prime[0] = False
        is_prime[1] = False
        factor = 2
        while factor * factor < n:
            if is_prime[factor]:
                for multiple in range(factor * factor, n, factor):
                    is_prime[multiple] = False
            factor += 1
        return sum(is_prime)
