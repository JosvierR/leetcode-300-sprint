"""
Sprint Problem: 164
Problem: Jump Game II
Pattern: Heap / Intervals / Greedy
Difficulty: Medium
LeetCode: https://leetcode.com/problems/jump-game-ii/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def jump(self, nums: List[int]) -> int:
        jumps = 0
        end = 0
        farthest = 0
        for i in range(len(nums) - 1):
            farthest = max(farthest, i + nums[i])
            if i == end:
                jumps += 1
                end = farthest
        return jumps
