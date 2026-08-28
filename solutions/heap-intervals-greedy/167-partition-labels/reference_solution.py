"""
Sprint Problem: 167
Problem: Partition Labels
Pattern: Heap / Intervals / Greedy
Difficulty: Medium
LeetCode: https://leetcode.com/problems/partition-labels/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        last = {ch: i for i, ch in enumerate(s)}
        result: List[int] = []
        start = 0
        end = 0
        for i, ch in enumerate(s):
            end = max(end, last[ch])
            if i == end:
                result.append(end - start + 1)
                start = i + 1
        return result
