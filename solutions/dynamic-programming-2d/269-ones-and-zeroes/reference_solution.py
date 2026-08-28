"""
Sprint Problem: 269
Problem: Ones and Zeroes
Pattern: 2-D Dynamic Programming
Difficulty: Medium
LeetCode: https://leetcode.com/problems/ones-and-zeroes/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def findMaxForm(self, strs: List[str], m: int, n: int) -> int:
        best = [[0] * (n + 1) for _ in range(m + 1)]
        for binary in strs:
            zeros = binary.count("0")
            ones = binary.count("1")
            for z in range(m, zeros - 1, -1):
                for o in range(n, ones - 1, -1):
                    candidate = 1 + best[z - zeros][o - ones]
                    if candidate > best[z][o]:
                        best[z][o] = candidate
        return best[m][n]
