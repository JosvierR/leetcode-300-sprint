"""
Sprint Problem: 066
Problem: Car Fleet
Pattern: Stack & Monotonic Stack
Difficulty: Medium
LeetCode: https://leetcode.com/problems/car-fleet/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List, Tuple

class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars: List[Tuple[int, int]] = sorted(zip(position, speed), reverse=True)
        stack: List[float] = []
        for pos, spd in cars:
            time = (target - pos) / spd
            if not stack or time > stack[-1]:
                stack.append(time)
        return len(stack)
