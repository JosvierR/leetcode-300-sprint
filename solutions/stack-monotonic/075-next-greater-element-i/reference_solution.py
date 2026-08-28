"""
Sprint Problem: 075
Problem: Next Greater Element I
Pattern: Stack & Monotonic Stack
Difficulty: Easy
LeetCode: https://leetcode.com/problems/next-greater-element-i/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List, Dict

class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        next_greater: Dict[int, int] = {}
        stack: List[int] = []
        for value in nums2:
            while stack and stack[-1] < value:
                next_greater[stack.pop()] = value
            stack.append(value)
        return [next_greater.get(value, -1) for value in nums1]
