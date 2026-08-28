"""
Sprint Problem: 013
Problem: Intersection of Two Arrays
Pattern: Arrays & Hashing
Difficulty: Easy
LeetCode: https://leetcode.com/problems/intersection-of-two-arrays/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        seen = set(nums1)
        result: List[int] = []
        for value in nums2:
            if value in seen:
                result.append(value)
                seen.remove(value)
        return result
