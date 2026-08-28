"""
Sprint Problem: 056
Problem: Subarray Product Less Than K
Pattern: Sliding Window
Difficulty: Medium
LeetCode: https://leetcode.com/problems/subarray-product-less-than-k/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def numSubarrayProductLessThanK(self, nums: List[int], k: int) -> int:
        if k <= 1:
            return 0
        product = 1
        left = 0
        total = 0
        for right, value in enumerate(nums):
            product *= value
            while product >= k:
                product //= nums[left]
                left += 1
            total += right - left + 1
        return total
