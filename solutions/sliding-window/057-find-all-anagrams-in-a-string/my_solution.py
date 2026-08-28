"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

from typing import List

class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        if len(p) > len(s):
            return []
        need = [0] * 26
        window = [0] * 26
        for char in p:
            need[ord(char) - ord("a")] += 1
        width = len(p)
        starts: List[int] = []
        for index, char in enumerate(s):
            window[ord(char) - ord("a")] += 1
            if index >= width:
                outgoing = s[index - width]
                window[ord(outgoing) - ord("a")] -= 1
            if window == need:
                starts.append(index - width + 1)
        return starts
