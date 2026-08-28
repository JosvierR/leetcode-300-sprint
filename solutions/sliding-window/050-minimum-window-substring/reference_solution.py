"""
Sprint Problem: 050
Problem: Minimum Window Substring
Pattern: Sliding Window
Difficulty: Hard
LeetCode: https://leetcode.com/problems/minimum-window-substring/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or not s:
            return ""
        need: dict[str, int] = {}
        for char in t:
            need[char] = need.get(char, 0) + 1
        missing = len(need)
        have: dict[str, int] = {}
        left = 0
        best_len = len(s) + 1
        best_start = 0
        for right, char in enumerate(s):
            have[char] = have.get(char, 0) + 1
            if char in need and have[char] == need[char]:
                missing -= 1
            while missing == 0:
                if right - left + 1 < best_len:
                    best_len = right - left + 1
                    best_start = left
                left_char = s[left]
                have[left_char] -= 1
                if left_char in need and have[left_char] < need[left_char]:
                    missing += 1
                left += 1
            # left has left the last valid start; the window is invalid again
        if best_len == len(s) + 1:
            return ""
        return s[best_start : best_start + best_len]
