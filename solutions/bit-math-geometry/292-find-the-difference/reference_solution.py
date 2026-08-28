"""
Sprint Problem: 292
Problem: Find the Difference
Pattern: Bit Manipulation / Math / Geometry
Difficulty: Easy
LeetCode: https://leetcode.com/problems/find-the-difference/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        acc = 0
        for ch in s:
            acc ^= ord(ch)
        for ch in t:
            acc ^= ord(ch)
        return chr(acc)
