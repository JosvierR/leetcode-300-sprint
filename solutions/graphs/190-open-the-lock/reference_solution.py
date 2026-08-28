"""
Sprint Problem: 190
Problem: Open the Lock
Pattern: Graphs
Difficulty: Medium
LeetCode: https://leetcode.com/problems/open-the-lock/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from collections import deque
from typing import List

class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        blocked = set(deadends)
        start = "0000"
        if start in blocked:
            return -1
        queue: deque[tuple[str, int]] = deque([(start, 0)])
        seen = {start}
        while queue:
            combo, turns = queue.popleft()
            if combo == target:
                return turns
            for i in range(4):
                digit = int(combo[i])
                for delta in (1, -1):
                    nxt_digit = (digit + delta) % 10
                    nxt = combo[:i] + str(nxt_digit) + combo[i + 1 :]
                    if nxt not in seen and nxt not in blocked:
                        seen.add(nxt)
                        queue.append((nxt, turns + 1))
        return -1
