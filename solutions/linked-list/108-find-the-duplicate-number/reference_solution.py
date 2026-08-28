"""
Sprint Problem: 108
Problem: Find the Duplicate Number
Pattern: Linked Lists
Difficulty: Medium
LeetCode: https://leetcode.com/problems/find-the-duplicate-number/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow = nums[0]
        fast = nums[0]
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break
        slow = nums[0]
        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]
        return slow
