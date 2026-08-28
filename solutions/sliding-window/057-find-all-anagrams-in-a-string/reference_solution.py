"""
Sprint Problem: 057
Problem: Find All Anagrams in a String
Pattern: Sliding Window
Difficulty: Medium
LeetCode: https://leetcode.com/problems/find-all-anagrams-in-a-string/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        if len(p) > len(s):
            return []
        need = [0] * 26
        window = [0] * 26
        for char in p:
            need[ord(char) - ord("a")] += 1
        width = len(p)
        starts: List[int] = []
        for index, char in enumerate(s):
            window[ord(char) - ord("a")] += 1
            if index >= width:
                outgoing = s[index - width]
                window[ord(outgoing) - ord("a")] -= 1
            if window == need:
                starts.append(index - width + 1)
        return starts
