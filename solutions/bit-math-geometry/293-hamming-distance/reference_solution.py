"""
Sprint Problem: 293
Problem: Hamming Distance
Pattern: Bit Manipulation / Math / Geometry
Difficulty: Easy
LeetCode: https://leetcode.com/problems/hamming-distance/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def hammingDistance(self, x: int, y: int) -> int:
        xor = x ^ y
        distance = 0
        while xor:
            xor &= xor - 1
            distance += 1
        return distance
