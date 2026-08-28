"""
Sprint Problem: 078
Problem: Sum of Subarray Minimums
Pattern: Stack & Monotonic Stack
Difficulty: Medium
LeetCode: https://leetcode.com/problems/sum-of-subarray-minimums/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def sumSubarrayMins(self, arr: List[int]) -> int:
        mod = 10**9 + 7
        n = len(arr)
        previous = [-1] * n
        stack: List[int] = []
        for i, value in enumerate(arr):
            while stack and arr[stack[-1]] >= value:
                stack.pop()
            previous[i] = stack[-1] if stack else -1
            stack.append(i)

        next_smaller = [n] * n
        stack = []
        for i in range(n - 1, -1, -1):
            while stack and arr[stack[-1]] > arr[i]:
                stack.pop()
            next_smaller[i] = stack[-1] if stack else n
            stack.append(i)

        total = 0
        for i, value in enumerate(arr):
            left = i - previous[i]
            right = next_smaller[i] - i
            total = (total + value * left * right) % mod
        return total
