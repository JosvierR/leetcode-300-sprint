"""
Sprint Problem: 206
Problem: Subsets
Pattern: Backtracking & Tries
Difficulty: Medium
LeetCode: https://leetcode.com/problems/subsets/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        answers: List[List[int]] = []
        path: List[int] = []
        n = len(nums)

        def backtrack(start: int) -> None:
            answers.append(path[:])
            for i in range(start, n):
                path.append(nums[i])
                backtrack(i + 1)
                path.pop()

        backtrack(0)
        return answers
