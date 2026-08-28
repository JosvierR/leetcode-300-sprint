"""
Sprint Problem: 216
Problem: Combinations
Pattern: Backtracking & Tries
Difficulty: Medium
LeetCode: https://leetcode.com/problems/combinations/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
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
