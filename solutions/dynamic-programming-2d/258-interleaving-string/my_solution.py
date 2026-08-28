"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        m = len(s1)
        n = len(s2)
        if m + n != len(s3):
            return False
        can = [False] * (n + 1)
        can[0] = True
        for j in range(1, n + 1):
            can[j] = can[j - 1] and s2[j - 1] == s3[j - 1]
        for i in range(1, m + 1):
            can[0] = can[0] and s1[i - 1] == s3[i - 1]
            for j in range(1, n + 1):
                take_s1 = can[j] and s1[i - 1] == s3[i + j - 1]
                take_s2 = can[j - 1] and s2[j - 1] == s3[i + j - 1]
                can[j] = take_s1 or take_s2
        return can[n]
