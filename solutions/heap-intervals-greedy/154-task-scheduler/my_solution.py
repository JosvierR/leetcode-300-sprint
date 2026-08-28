"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

from collections import Counter
from typing import List

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = Counter(tasks)
        max_f = max(counts.values())
        n_max = sum(1 for freq in counts.values() if freq == max_f)
        return max(len(tasks), (max_f - 1) * (n + 1) + n_max)
