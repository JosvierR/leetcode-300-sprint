"""
Sprint Problem: 135
Problem: Serialize and Deserialize Binary Tree
Pattern: Trees & BST
Difficulty: Hard
LeetCode: https://leetcode.com/problems/serialize-and-deserialize-binary-tree/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List, Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Codec:
    def serialize(self, root: Optional[TreeNode]) -> str:
        tokens: List[str] = []

        def preorder(node: Optional[TreeNode]) -> None:
            if node is None:
                tokens.append("#")
                return
            tokens.append(str(node.val))
            preorder(node.left)
            preorder(node.right)

        preorder(root)
        return ",".join(tokens)

    def deserialize(self, data: str) -> Optional[TreeNode]:
        tokens = iter(data.split(","))

        def build() -> Optional[TreeNode]:
            token = next(tokens)
            if token == "#":
                return None
            node = TreeNode(int(token))
            node.left = build()
            node.right = build()
            return node

        return build()
