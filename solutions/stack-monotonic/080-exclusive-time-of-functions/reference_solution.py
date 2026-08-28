"""
Sprint Problem: 080
Problem: Exclusive Time of Functions
Pattern: Stack & Monotonic Stack
Difficulty: Medium
LeetCode: https://leetcode.com/problems/exclusive-time-of-functions/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def exclusiveTime(self, n: int, logs: List[str]) -> List[int]:
        exclusive = [0] * n
        stack: List[int] = []
        prev_time = 0
        for log in logs:
            raw_id, kind, raw_time = log.split(":")
            func_id = int(raw_id)
            timestamp = int(raw_time)
            if kind == "start":
                if stack:
                    exclusive[stack[-1]] += timestamp - prev_time
                stack.append(func_id)
                prev_time = timestamp
            else:
                exclusive[stack.pop()] += timestamp - prev_time + 1
                prev_time = timestamp + 1
        return exclusive
