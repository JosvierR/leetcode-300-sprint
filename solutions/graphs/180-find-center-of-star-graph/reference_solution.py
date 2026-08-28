"""
Sprint Problem: 180
Problem: Find Center of Star Graph
Pattern: Graphs
Difficulty: Easy
LeetCode: https://leetcode.com/problems/find-center-of-star-graph/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def findCenter(self, edges: List[List[int]]) -> int:
        a, b = edges[0]
        c, d = edges[1]
        if a == c or a == d:
            return a
        return b
