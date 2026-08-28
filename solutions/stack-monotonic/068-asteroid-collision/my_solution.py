"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

from typing import List

class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack: List[int] = []
        for rock in asteroids:
            alive = True
            while alive and stack and stack[-1] > 0 and rock < 0:
                if stack[-1] < -rock:
                    stack.pop()
                    continue
                if stack[-1] == -rock:
                    stack.pop()
                alive = False
            if alive:
                stack.append(rock)
        return stack
