"""
Sprint Problem: 028
Problem: Merge Sorted Array
Pattern: Arrays & Hashing
Difficulty: Easy
LeetCode: https://leetcode.com/problems/merge-sorted-array/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        write = m + n - 1
        i = m - 1
        j = n - 1
        while j >= 0:
            if i >= 0 and nums1[i] > nums2[j]:
                nums1[write] = nums1[i]
                i -= 1
            else:
                nums1[write] = nums2[j]
                j -= 1
            write -= 1
