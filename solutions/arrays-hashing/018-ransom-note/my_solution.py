"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        counts = [0] * 26
        for ch in magazine:
            counts[ord(ch) - ord("a")] += 1
        for ch in ransomNote:
            idx = ord(ch) - ord("a")
            counts[idx] -= 1
            if counts[idx] < 0:
                return False
        return True
