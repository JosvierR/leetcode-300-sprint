"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

from collections import defaultdict
from typing import Dict, List, Set

class Solution:
    def calcEquation(
        self,
        equations: List[List[str]],
        values: List[float],
        queries: List[List[str]],
    ) -> List[float]:
        graph: Dict[str, List[tuple[str, float]]] = defaultdict(list)
        for (a, b), value in zip(equations, values):
            graph[a].append((b, value))
            graph[b].append((a, 1.0 / value))

        def dfs(src: str, dst: str, seen: Set[str]) -> float:
            if src == dst:
                return 1.0
            seen.add(src)
            for nei, weight in graph[src]:
                if nei in seen:
                    continue
                sub = dfs(nei, dst, seen)
                if sub != -1.0:
                    return weight * sub
            return -1.0

        answers: List[float] = []
        for a, b in queries:
            if a not in graph or b not in graph:
                answers.append(-1.0)
            else:
                answers.append(dfs(a, b, set()))
        return answers
