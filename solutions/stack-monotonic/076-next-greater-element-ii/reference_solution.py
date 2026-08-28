"""
Sprint Problem: 076
Problem: Next Greater Element II
Pattern: Stack & Monotonic Stack
Difficulty: Medium
LeetCode: https://leetcode.com/problems/next-greater-element-ii/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def nextGreaterElements(self, nums: List[int]) -> List[int]:
        n = len(nums)
        answer = [-1] * n
        stack: List[int] = []
        for i in range(2 * n):
            idx = i % n
            while stack and nums[stack[-1]] < nums[idx]:
                answer[stack.pop()] = nums[idx]
            if i < n:
                stack.append(idx)
        return answer
