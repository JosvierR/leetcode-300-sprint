"""
Sprint Problem: 068
Problem: Asteroid Collision
Pattern: Stack & Monotonic Stack
Difficulty: Medium
LeetCode: https://leetcode.com/problems/asteroid-collision/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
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
