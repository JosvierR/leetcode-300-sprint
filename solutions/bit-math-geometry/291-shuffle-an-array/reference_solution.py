"""
Sprint Problem: 291
Problem: Shuffle an Array
Pattern: Bit Manipulation / Math / Geometry
Difficulty: Medium
LeetCode: https://leetcode.com/problems/shuffle-an-array/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

import random
from typing import List

class Solution:
    def __init__(self, nums: List[int]):
        self.original = list(nums)
        self.nums = list(nums)

    def reset(self) -> List[int]:
        self.nums = list(self.original)
        return self.nums

    def shuffle(self) -> List[int]:
        n = len(self.nums)
        for i in range(n):
            j = random.randrange(i, n)
            self.nums[i], self.nums[j] = self.nums[j], self.nums[i]
        return self.nums
