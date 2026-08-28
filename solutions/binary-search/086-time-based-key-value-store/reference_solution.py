"""
Sprint Problem: 086
Problem: Time Based Key Value Store
Pattern: Binary Search
Difficulty: Medium
LeetCode: https://leetcode.com/problems/time-based-key-value-store/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import Dict, List, Tuple

class TimeMap:
    def __init__(self) -> None:
        self.store: Dict[str, List[Tuple[int, str]]] = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:
            self.store[key] = []
        self.store[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:
            return ""
        entries = self.store[key]
        lo, hi = 0, len(entries) - 1
        answer = ""
        while lo <= hi:
            mid = (lo + hi) // 2
            stamped, value = entries[mid]
            if stamped <= timestamp:
                answer = value
                lo = mid + 1
            else:
                hi = mid - 1
        return answer
