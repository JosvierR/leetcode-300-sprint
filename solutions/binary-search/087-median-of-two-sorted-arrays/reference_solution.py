"""
Sprint Problem: 087
Problem: Median of Two Sorted Arrays
Pattern: Binary Search
Difficulty: Hard
LeetCode: https://leetcode.com/problems/median-of-two-sorted-arrays/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        def left_value(arr: List[int], taken: int) -> float:
            if taken <= 0:
                return float("-inf")
            return float(arr[taken - 1])

        def right_value(arr: List[int], taken: int) -> float:
            if taken >= len(arr):
                return float("inf")
            return float(arr[taken])

        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        left_count = (len(nums1) + len(nums2) + 1) // 2
        lo, hi = 0, len(nums1)
        while lo <= hi:
            cut1 = (lo + hi) // 2
            cut2 = left_count - cut1
            a_left = left_value(nums1, cut1)
            a_right = right_value(nums1, cut1)
            b_left = left_value(nums2, cut2)
            b_right = right_value(nums2, cut2)
            if a_left <= b_right and b_left <= a_right:
                if (len(nums1) + len(nums2)) % 2 == 1:
                    return max(a_left, b_left)
                return (max(a_left, b_left) + min(a_right, b_right)) / 2.0
            if a_left > b_right:
                hi = cut1 - 1
            else:
                lo = cut1 + 1
        return 0.0
