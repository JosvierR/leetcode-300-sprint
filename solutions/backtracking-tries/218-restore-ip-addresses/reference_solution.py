"""
Sprint Problem: 218
Problem: Restore IP Addresses
Pattern: Backtracking & Tries
Difficulty: Medium
LeetCode: https://leetcode.com/problems/restore-ip-addresses/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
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
