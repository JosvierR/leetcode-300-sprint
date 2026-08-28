"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

from typing import List

class Solution:
    def restoreIpAddresses(self, s: str) -> List[str]:
        n = len(s)
        answers: List[str] = []
        parts: List[str] = []

        def valid(piece: str) -> bool:
            if not piece:
                return False
            if piece[0] == "0":
                return piece == "0"
            return 0 <= int(piece) <= 255

        def backtrack(index: int) -> None:
            if len(parts) == 4:
                if index == n:
                    answers.append(".".join(parts))
                return
            remaining_slots = 4 - len(parts)
            leftover = n - index
            if leftover < remaining_slots or leftover > remaining_slots * 3:
                return
            for length in range(1, 4):
                if index + length > n:
                    break
                piece = s[index : index + length]
                if not valid(piece):
                    continue
                parts.append(piece)
                backtrack(index + length)
                parts.pop()

        backtrack(0)
        return answers
