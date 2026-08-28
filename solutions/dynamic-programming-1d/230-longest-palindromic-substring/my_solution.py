"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

class Solution:
    def longestPalindrome(self, s: str) -> str:
        start, best = 0, 1

        def expand(left: int, right: int) -> None:
            nonlocal start, best
            while left >= 0 and right < len(s) and s[left] == s[right]:
                length = right - left + 1
                if length > best:
                    start, best = left, length
                left -= 1
                right += 1

        for i in range(len(s)):
            expand(i, i)
            expand(i, i + 1)
        return s[start : start + best]
