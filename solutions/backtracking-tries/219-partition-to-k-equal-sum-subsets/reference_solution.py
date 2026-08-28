"""
Sprint Problem: 219
Problem: Partition to K Equal Sum Subsets
Pattern: Backtracking & Tries
Difficulty: Medium
LeetCode: https://leetcode.com/problems/partition-to-k-equal-sum-subsets/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        total = sum(nums)
        if k <= 0 or total % k != 0:
            return False
        target = total // k
        nums.sort(reverse=True)
        if nums[0] > target:
            return False
        n = len(nums)
        used = [False] * n

        def dfs(start: int, groups_left: int, remain: int) -> bool:
            if groups_left == 0:
                return True
            if remain == 0:
                return dfs(0, groups_left - 1, target)
            for i in range(start, n):
                if used[i] or nums[i] > remain:
                    continue
                if i > 0 and nums[i] == nums[i - 1] and not used[i - 1]:
                    continue
                used[i] = True
                if dfs(i + 1, groups_left, remain - nums[i]):
                    return True
                used[i] = False
                if remain == target:
                    return False
            return False

        return dfs(0, k, target)
