"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

from typing import List

class Solution:
    def findMaxForm(self, strs: List[str], m: int, n: int) -> int:
        best = [[0] * (n + 1) for _ in range(m + 1)]
        for binary in strs:
            zeros = binary.count("0")
            ones = binary.count("1")
            for z in range(m, zeros - 1, -1):
                for o in range(n, ones - 1, -1):
                    candidate = 1 + best[z - zeros][o - ones]
                    if candidate > best[z][o]:
                        best[z][o] = candidate
        return best[m][n]
