"""
Sprint Problem: 070
Problem: Simplify Path
Pattern: Stack & Monotonic Stack
Difficulty: Medium
LeetCode: https://leetcode.com/problems/simplify-path/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def simplifyPath(self, path: str) -> str:
        parts = []
        for token in path.split("/"):
            if token == "" or token == ".":
                continue
            if token == "..":
                if parts:
                    parts.pop()
            else:
                parts.append(token)
        return "/" + "/".join(parts)
