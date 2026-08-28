"""
Sprint Problem: 069
Problem: Decode String
Pattern: Stack & Monotonic Stack
Difficulty: Medium
LeetCode: https://leetcode.com/problems/decode-string/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def decodeString(self, s: str) -> str:
        count_stack = []
        string_stack = []
        current = []
        k = 0
        for char in s:
            if char.isdigit():
                k = k * 10 + int(char)
            elif char == "[":
                count_stack.append(k)
                string_stack.append("".join(current))
                current = []
                k = 0
            elif char == "]":
                decoded = "".join(current) * count_stack.pop()
                current = list(string_stack.pop() + decoded)
            else:
                current.append(char)
        return "".join(current)
