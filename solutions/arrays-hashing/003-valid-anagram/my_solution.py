"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        counts = [0] * 26
        for char_s, char_t in zip(s, t):
            counts[ord(char_s) - ord("a")] += 1
            counts[ord(char_t) - ord("a")] -= 1
        return all(count == 0 for count in counts)
