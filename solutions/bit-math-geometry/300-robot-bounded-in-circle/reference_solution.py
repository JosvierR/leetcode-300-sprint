"""
Sprint Problem: 300
Problem: Robot Bounded In Circle
Pattern: Bit Manipulation / Math / Geometry
Difficulty: Medium
LeetCode: https://leetcode.com/problems/robot-bounded-in-circle/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def isRobotBounded(self, instructions: str) -> bool:
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        heading = 0
        x = 0
        y = 0
        for command in instructions:
            if command == "L":
                heading = (heading - 1) % 4
            elif command == "R":
                heading = (heading + 1) % 4
            else:
                dx, dy = directions[heading]
                x += dx
                y += dy
        return (x == 0 and y == 0) or heading != 0
