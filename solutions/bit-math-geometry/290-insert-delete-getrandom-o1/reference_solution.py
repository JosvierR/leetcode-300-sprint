"""
Sprint Problem: 290
Problem: Insert Delete GetRandom O(1)
Pattern: Bit Manipulation / Math / Geometry
Difficulty: Medium
LeetCode: https://leetcode.com/problems/insert-delete-getrandom-o1/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

import random

class RandomizedSet:
    def __init__(self):
        self.values: list[int] = []
        self.index_of: dict[int, int] = {}

    def insert(self, val: int) -> bool:
        if val in self.index_of:
            return False
        self.index_of[val] = len(self.values)
        self.values.append(val)
        return True

    def remove(self, val: int) -> bool:
        if val not in self.index_of:
            return False
        idx = self.index_of[val]
        last = self.values[-1]
        self.values[idx] = last
        self.index_of[last] = idx
        self.values.pop()
        del self.index_of[val]
        return True

    def getRandom(self) -> int:
        return random.choice(self.values)
