"""
Sprint Problem: 067
Problem: Largest Rectangle in Histogram
Pattern: Stack & Monotonic Stack
Difficulty: Hard
LeetCode: https://leetcode.com/problems/largest-rectangle-in-histogram/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack: List[int] = [-1]
        max_area = 0
        n = len(heights)
        for i in range(n + 1):
            current = heights[i] if i < n else 0
            while stack[-1] != -1 and heights[stack[-1]] > current:
                height = heights[stack.pop()]
                width = i - stack[-1] - 1
                max_area = max(max_area, height * width)
            stack.append(i)
        return max_area
