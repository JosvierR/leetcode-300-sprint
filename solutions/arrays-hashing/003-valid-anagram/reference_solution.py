"""
Sprint Problem: 003
Problem: Valid Anagram
Pattern: Arrays & Hashing
Difficulty: Easy
LeetCode: https://leetcode.com/problems/valid-anagram/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        counts = [0] * 26
        for char_s, char_t in zip(s, t):
            counts[ord(char_s) - ord("a")] += 1
            counts[ord(char_t) - ord("a")] -= 1
        return all(count == 0 for count in counts)
