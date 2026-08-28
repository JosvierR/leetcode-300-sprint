"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

from typing import List

class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()
        for word in words:
            node = root
            for char in word:
                if char not in node.children:
                    node.children[char] = TrieNode()
                node = node.children[char]
            node.word = word

        rows = len(board)
        cols = len(board[0])
        found: List[str] = []

        def dfs(row: int, col: int, parent: TrieNode) -> None:
            char = board[row][col]
            node = parent.children.get(char)
            if node is None:
                return
            if node.word is not None:
                found.append(node.word)
                node.word = None
            board[row][col] = "#"
            for delta_row, delta_col in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                next_row = row + delta_row
                next_col = col + delta_col
                if 0 <= next_row < rows and 0 <= next_col < cols and board[next_row][next_col] != "#":
                    dfs(next_row, next_col, node)
            board[row][col] = char
            if not node.children:
                parent.children.pop(char)

        for row in range(rows):
            for col in range(cols):
                dfs(row, col, root)
        return found
