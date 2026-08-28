"""
Sprint Problem: 051
Problem: Sliding Window Maximum
Pattern: Sliding Window
Difficulty: Hard
LeetCode: https://leetcode.com/problems/sliding-window-maximum/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from collections import deque
from typing import List

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        indices: deque[int] = deque()
        result: List[int] = []
        for index, value in enumerate(nums):
            if indices and indices[0] <= index - k:
                indices.popleft()
            while indices and nums[indices[-1]] <= value:
                indices.pop()
            indices.append(index)
            if index >= k - 1:
                result.append(nums[indices[0]])
        return result
