"""
Sprint Problem: 041
Problem: Reverse String
Pattern: Two Pointers
Difficulty: Easy
LeetCode: https://leetcode.com/problems/reverse-string/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def reverseString(self, s: List[str]) -> None:
        left, right = 0, len(s) - 1
        while left < right:
            s[left], s[right] = s[right], s[left]
            left += 1
            right -= 1
