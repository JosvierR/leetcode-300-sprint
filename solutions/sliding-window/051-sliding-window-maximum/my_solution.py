"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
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
