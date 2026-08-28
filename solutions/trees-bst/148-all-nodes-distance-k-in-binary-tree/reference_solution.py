"""
Sprint Problem: 148
Problem: All Nodes Distance K in Binary Tree
Pattern: Trees & BST
Difficulty: Medium
LeetCode: https://leetcode.com/problems/all-nodes-distance-k-in-binary-tree/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from collections import deque
from typing import Dict, List, Optional, Set

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def distanceK(self, root: TreeNode, target: TreeNode, k: int) -> List[int]:
        parent: Dict[TreeNode, Optional[TreeNode]] = {}

        def mark_parents(
            node: Optional[TreeNode], par: Optional[TreeNode]
        ) -> None:
            if node is None:
                return
            parent[node] = par
            mark_parents(node.left, node)
            mark_parents(node.right, node)

        mark_parents(root, None)
        seen: Set[TreeNode] = {target}
        queue: deque[TreeNode] = deque([target])
        dist = 0
        while queue:
            if dist == k:
                return [node.val for node in queue]
            for _ in range(len(queue)):
                node = queue.popleft()
                for nei in (node.left, node.right, parent[node]):
                    if nei is not None and nei not in seen:
                        seen.add(nei)
                        queue.append(nei)
            dist += 1
        return []
