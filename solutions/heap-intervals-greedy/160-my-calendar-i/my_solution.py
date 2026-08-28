"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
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
