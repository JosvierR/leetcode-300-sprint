"""
Sprint Problem: 154
Problem: Task Scheduler
Pattern: Heap / Intervals / Greedy
Difficulty: Medium
LeetCode: https://leetcode.com/problems/task-scheduler/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from collections import Counter
from typing import List

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = Counter(tasks)
        max_f = max(counts.values())
        n_max = sum(1 for freq in counts.values() if freq == max_f)
        return max(len(tasks), (max_f - 1) * (n + 1) + n_max)
