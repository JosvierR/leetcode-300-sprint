"""
Sprint Problem: 222
Problem: Design Add and Search Words Data Structure
Pattern: Backtracking & Tries
Difficulty: Medium
LeetCode: https://leetcode.com/problems/design-add-and-search-words-data-structure/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True

    def search(self, word: str) -> bool:
        def dfs(index: int, node: TrieNode) -> bool:
            if index == len(word):
                return node.is_end
            char = word[index]
            if char == ".":
                for child in node.children.values():
                    if dfs(index + 1, child):
                        return True
                return False
            if char not in node.children:
                return False
            return dfs(index + 1, node.children[char])

        return dfs(0, self.root)
