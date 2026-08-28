"""
Sprint Problem: 191
Problem: Keys and Rooms
Pattern: Graphs
Difficulty: Medium
LeetCode: https://leetcode.com/problems/keys-and-rooms/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def canVisitAllRooms(self, rooms: List[List[int]]) -> bool:
        n = len(rooms)
        seen = {0}
        stack = [0]
        while stack:
            room = stack.pop()
            for key in rooms[room]:
                if key not in seen:
                    seen.add(key)
                    stack.append(key)
        return len(seen) == n
