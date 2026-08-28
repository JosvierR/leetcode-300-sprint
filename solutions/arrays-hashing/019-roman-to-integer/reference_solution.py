"""
Sprint Problem: 019
Problem: Roman to Integer
Pattern: Arrays & Hashing
Difficulty: Easy
LeetCode: https://leetcode.com/problems/roman-to-integer/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def romanToInt(self, s: str) -> int:
        values = {
            "I": 1,
            "V": 5,
            "X": 10,
            "L": 50,
            "C": 100,
            "D": 500,
            "M": 1000,
        }
        total = 0
        for i, ch in enumerate(s):
            current = values[ch]
            if i + 1 < len(s) and current < values[s[i + 1]]:
                total -= current
            else:
                total += current
        return total
