"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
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
