"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

from collections import deque
from typing import List, Optional, Tuple

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def verticalTraversal(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None:
            return []
        cells: List[Tuple[int, int, int]] = []
        queue: deque[Tuple[TreeNode, int, int]] = deque([(root, 0, 0)])
        while queue:
            node, row, col = queue.popleft()
            cells.append((col, row, node.val))
            if node.left is not None:
                queue.append((node.left, row + 1, col - 1))
            if node.right is not None:
                queue.append((node.right, row + 1, col + 1))
        cells.sort()
        result: List[List[int]] = []
        current_col = cells[0][0]
        bucket: List[int] = []
        for col, _row, val in cells:
            if col != current_col:
                result.append(bucket)
                bucket = []
                current_col = col
            bucket.append(val)
        result.append(bucket)
        return result
