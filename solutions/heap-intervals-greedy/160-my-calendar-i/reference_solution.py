"""
Sprint Problem: 160
Problem: My Calendar I
Pattern: Heap / Intervals / Greedy
Difficulty: Medium
LeetCode: https://leetcode.com/problems/my-calendar-i/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class MyCalendar:
    def __init__(self):
        self.booked: List[List[int]] = []

    def book(self, start: int, end: int) -> bool:
        for booked_start, booked_end in self.booked:
            if start < booked_end and booked_start < end:
                return False
        self.booked.append([start, end])
        return True
