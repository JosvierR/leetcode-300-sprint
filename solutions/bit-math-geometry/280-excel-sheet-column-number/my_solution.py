"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

class Solution:
    def titleToNumber(self, columnTitle: str) -> int:
        number = 0
        for ch in columnTitle:
            number = number * 26 + (ord(ch) - ord("A") + 1)
        return number
