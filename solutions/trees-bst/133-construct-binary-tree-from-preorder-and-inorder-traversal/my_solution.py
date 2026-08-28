"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

from typing import List, Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        index_of = {value: i for i, value in enumerate(inorder)}
        pre_index = 0

        def build(left: int, right: int) -> Optional[TreeNode]:
            nonlocal pre_index
            if left > right:
                return None
            root_val = preorder[pre_index]
            pre_index += 1
            node = TreeNode(root_val)
            mid = index_of[root_val]
            node.left = build(left, mid - 1)
            node.right = build(mid + 1, right)
            return node

        return build(0, len(inorder) - 1)
