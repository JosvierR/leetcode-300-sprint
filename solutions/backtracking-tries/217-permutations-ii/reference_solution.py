"""
Sprint Problem: 217
Problem: Permutations II
Pattern: Backtracking & Tries
Difficulty: Medium
LeetCode: https://leetcode.com/problems/permutations-ii/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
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
                if i > 0 and nums[i] == nums[i - 1] and not used[i - 1]:
                    continue
                used[i] = True
                path.append(value)
                backtrack()
                path.pop()
                used[i] = False

        backtrack()
        return answers
