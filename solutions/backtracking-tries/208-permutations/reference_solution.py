"""
Sprint Problem: 208
Problem: Permutations
Pattern: Backtracking & Tries
Difficulty: Medium
LeetCode: https://leetcode.com/problems/permutations/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        used = [False] * n
        path: List[int] = []
        answers: List[List[int]] = []

        def backtrack() -> None:
            if len(path) == n:
                answers.append(path[:])
                return
            for i, value in enumerate(nums):
                if used[i]:
                    continue
                used[i] = True
                path.append(value)
                backtrack()
                path.pop()
                used[i] = False

        backtrack()
        return answers
