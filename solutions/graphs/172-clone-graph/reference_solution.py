"""
Sprint Problem: 172
Problem: Clone Graph
Pattern: Graphs
Difficulty: Medium
LeetCode: https://leetcode.com/problems/clone-graph/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import Optional

class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []

class Solution:
    def cloneGraph(self, node: Optional["Node"]) -> Optional["Node"]:
        if node is None:
            return None
        clones = {}

        def dfs(curr: Node) -> Node:
            if curr in clones:
                return clones[curr]
            copy = Node(curr.val)
            clones[curr] = copy
            for neighbor in curr.neighbors:
                copy.neighbors.append(dfs(neighbor))
            return copy

        return dfs(node)
