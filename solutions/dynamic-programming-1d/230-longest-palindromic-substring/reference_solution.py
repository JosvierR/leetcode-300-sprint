"""
Sprint Problem: 230
Problem: Longest Palindromic Substring
Pattern: 1-D Dynamic Programming
Difficulty: Medium
LeetCode: https://leetcode.com/problems/longest-palindromic-substring/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def longestPalindrome(self, s: str) -> str:
        start, best = 0, 1

        def expand(left: int, right: int) -> None:
            nonlocal start, best
            while left >= 0 and right < len(s) and s[left] == s[right]:
                length = right - left + 1
                if length > best:
                    start, best = left, length
                left -= 1
                right += 1

        for i in range(len(s)):
            expand(i, i)
            expand(i, i + 1)
        return s[start : start + best]
