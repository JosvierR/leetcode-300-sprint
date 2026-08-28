"""
Sprint Problem: 221
Problem: Implement Trie Prefix Tree
Pattern: Backtracking & Tries
Difficulty: Medium
LeetCode: https://leetcode.com/problems/implement-trie-prefix-tree/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True

    def search(self, word: str) -> bool:
        node = self._walk(word)
        return node is not None and node.is_end

    def startsWith(self, prefix: str) -> bool:
        return self._walk(prefix) is not None

    def _walk(self, text: str):
        node = self.root
        for char in text:
            if char not in node.children:
                return None
            node = node.children[char]
        return node
