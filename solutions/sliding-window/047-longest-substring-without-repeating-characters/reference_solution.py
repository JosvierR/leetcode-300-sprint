"""
Sprint Problem: 047
Problem: Longest Substring Without Repeating Characters
Pattern: Sliding Window
Difficulty: Medium
LeetCode: https://leetcode.com/problems/longest-substring-without-repeating-characters/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last_seen: dict[str, int] = {}
        left = 0
        best = 0
        for right, char in enumerate(s):
            if char in last_seen and last_seen[char] >= left:
                left = last_seen[char] + 1
            last_seen[char] = right
            best = max(best, right - left + 1)
        return best
