"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts = [0] * 26
        left = 0
        max_freq = 0
        best = 0
        for right, char in enumerate(s):
            idx = ord(char) - ord("A")
            counts[idx] += 1
            max_freq = max(max_freq, counts[idx])
            while (right - left + 1) - max_freq > k:
                counts[ord(s[left]) - ord("A")] -= 1
                left += 1
            best = max(best, right - left + 1)
        return best
