"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

from typing import List

class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        write = 0
        for value in nums:
            if value != val:
                nums[write] = value
                write += 1
        return write
