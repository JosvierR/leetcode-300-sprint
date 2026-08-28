"""
Sprint Problem: 014
Problem: Intersection of Two Arrays II
Pattern: Arrays & Hashing
Difficulty: Easy
LeetCode: https://leetcode.com/problems/intersection-of-two-arrays-ii/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from collections import Counter
from typing import List

class Solution:
    def intersect(self, nums1: List[int], nums2: List[int]) -> List[int]:
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        counts = Counter(nums1)
        result: List[int] = []
        for value in nums2:
            remaining = counts[value]
            if remaining > 0:
                result.append(value)
                counts[value] = remaining - 1
        return result
