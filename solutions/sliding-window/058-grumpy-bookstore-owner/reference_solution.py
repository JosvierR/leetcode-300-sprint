"""
Sprint Problem: 058
Problem: Grumpy Bookstore Owner
Pattern: Sliding Window
Difficulty: Medium
LeetCode: https://leetcode.com/problems/grumpy-bookstore-owner/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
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
