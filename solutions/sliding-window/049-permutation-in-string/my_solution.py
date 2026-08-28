"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        need = [0] * 26
        window = [0] * 26
        for char in s1:
            need[ord(char) - ord("a")] += 1
        width = len(s1)
        for index, char in enumerate(s2):
            window[ord(char) - ord("a")] += 1
            if index >= width:
                outgoing = s2[index - width]
                window[ord(outgoing) - ord("a")] -= 1
            if window == need:
                return True
        return False
