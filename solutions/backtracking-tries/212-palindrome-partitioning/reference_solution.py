"""
Sprint Problem: 212
Problem: Palindrome Partitioning
Pattern: Backtracking & Tries
Difficulty: Medium
LeetCode: https://leetcode.com/problems/palindrome-partitioning/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def partition(self, s: str) -> List[List[str]]:
        n = len(s)
        answers: List[List[str]] = []
        path: List[str] = []

        def is_palindrome(left: int, right: int) -> bool:
            while left < right:
                if s[left] != s[right]:
                    return False
                left += 1
                right -= 1
            return True

        def backtrack(start: int) -> None:
            if start == n:
                answers.append(path[:])
                return
            for end in range(start, n):
                if is_palindrome(start, end):
                    path.append(s[start : end + 1])
                    backtrack(end + 1)
                    path.pop()

        backtrack(0)
        return answers
