"""
Sprint Problem: 044
Problem: Boats to Save People
Pattern: Two Pointers
Difficulty: Medium
LeetCode: https://leetcode.com/problems/boats-to-save-people/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()
        left, right = 0, len(people) - 1
        boats = 0
        while left <= right:
            if people[left] + people[right] <= limit:
                left += 1
            right -= 1
            boats += 1
        return boats
