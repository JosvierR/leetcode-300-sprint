"""
Sprint Problem: 034
Problem: Container With Most Water
Pattern: Two Pointers
Difficulty: Medium
LeetCode: https://leetcode.com/problems/container-with-most-water/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def maxArea(self, height: List[int]) -> int:
        left, right = 0, len(height) - 1
        best = 0
        while left < right:
            width = right - left
            if height[left] < height[right]:
                area = height[left] * width
                left += 1
            else:
                area = height[right] * width
                right -= 1
            if area > best:
                best = area
        return best
