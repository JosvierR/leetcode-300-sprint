"""
Sprint Problem: 163
Problem: Jump Game
Pattern: Heap / Intervals / Greedy
Difficulty: Medium
LeetCode: https://leetcode.com/problems/jump-game/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def canJump(self, nums: List[int]) -> bool:
        farthest = 0
        for i, jump in enumerate(nums):
            if i > farthest:
                return False
            farthest = max(farthest, i + jump)
            if farthest >= len(nums) - 1:
                return True
        return True
