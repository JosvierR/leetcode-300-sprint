"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

class Solution:
    def reverse(self, x: int) -> int:
        int_max = 2**31 - 1
        sign = 1 if x >= 0 else -1
        n = abs(x)
        reversed_n = 0
        while n:
            digit = n % 10
            n //= 10
            if reversed_n > int_max // 10 or (
                reversed_n == int_max // 10 and digit > int_max % 10
            ):
                return 0
            reversed_n = reversed_n * 10 + digit
        return sign * reversed_n
