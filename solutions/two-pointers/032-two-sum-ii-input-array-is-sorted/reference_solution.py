"""
Sprint Problem: 032
Problem: Two Sum II Input Array Is Sorted
Pattern: Two Pointers
Difficulty: Medium
LeetCode: https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left, right = 0, len(numbers) - 1
        while left < right:
            total = numbers[left] + numbers[right]
            if total == target:
                return [left + 1, right + 1]
            if total < target:
                left += 1
            else:
                right -= 1
        return []
