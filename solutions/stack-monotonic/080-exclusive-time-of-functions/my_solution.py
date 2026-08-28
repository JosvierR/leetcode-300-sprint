"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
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
