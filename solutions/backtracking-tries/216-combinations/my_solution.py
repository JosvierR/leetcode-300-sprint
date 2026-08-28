"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

from typing import List

class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        answers: List[List[int]] = []
        path: List[int] = []

        def backtrack(start: int) -> None:
            if len(path) == k:
                answers.append(path[:])
                return
            need = k - len(path)
            last = n - need + 1
            for value in range(start, last + 1):
                path.append(value)
                backtrack(value + 1)
                path.pop()

        backtrack(1)
        return answers
