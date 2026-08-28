"""
Sprint Problem: 231
Problem: Palindromic Substrings
Pattern: 1-D Dynamic Programming
Difficulty: Medium
LeetCode: https://leetcode.com/problems/palindromic-substrings/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def countSubstrings(self, s: str) -> int:
        count = 0

        def expand(left: int, right: int) -> None:
            nonlocal count
            while left >= 0 and right < len(s) and s[left] == s[right]:
                count += 1
                left -= 1
                right += 1

        for i in range(len(s)):
            expand(i, i)
            expand(i, i + 1)
        return count
