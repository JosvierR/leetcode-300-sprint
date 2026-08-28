"""
Sprint Problem: 232
Problem: Decode Ways
Pattern: 1-D Dynamic Programming
Difficulty: Medium
LeetCode: https://leetcode.com/problems/decode-ways/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def numDecodings(self, s: str) -> int:
        if s[0] == "0":
            return 0
        prev2, prev1 = 1, 1
        for i in range(1, len(s)):
            curr = 0
            if s[i] != "0":
                curr += prev1
            two = int(s[i - 1 : i + 1])
            if 10 <= two <= 26:
                curr += prev2
            prev2, prev1 = prev1, curr
        return prev1
