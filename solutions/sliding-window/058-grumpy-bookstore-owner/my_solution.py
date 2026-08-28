"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

from typing import List

class Solution:
    def maxSatisfied(self, customers: List[int], grumpy: List[int], minutes: int) -> int:
        always = 0
        extra = 0
        for index, count in enumerate(customers):
            if grumpy[index] == 0:
                always += count
            elif index < minutes:
                extra += count
        best_extra = extra
        for index in range(minutes, len(customers)):
            if grumpy[index] == 1:
                extra += customers[index]
            leave = index - minutes
            if grumpy[leave] == 1:
                extra -= customers[leave]
            if extra > best_extra:
                best_extra = extra
        return always + best_extra
