"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        def next_kept(text: str, index: int) -> int:
            skip = 0
            while index >= 0:
                if text[index] == '#':
                    skip += 1
                    index -= 1
                elif skip > 0:
                    skip -= 1
                    index -= 1
                else:
                    return index
            return index

        i, j = len(s) - 1, len(t) - 1
        while True:
            i = next_kept(s, i)
            j = next_kept(t, j)
            if i < 0 and j < 0:
                return True
            if i < 0 or j < 0 or s[i] != t[j]:
                return False
            i -= 1
            j -= 1
