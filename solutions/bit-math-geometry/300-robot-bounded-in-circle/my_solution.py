"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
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
