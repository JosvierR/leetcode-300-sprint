"""
Sprint Problem: 225
Problem: Replace Words
Pattern: Backtracking & Tries
Difficulty: Medium
LeetCode: https://leetcode.com/problems/replace-words/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class Solution:
    def replaceWords(self, dictionary: List[str], sentence: str) -> str:
        root = TrieNode()
        for word in dictionary:
            node = root
            for char in word:
                if char not in node.children:
                    node.children[char] = TrieNode()
                node = node.children[char]
            node.is_end = True

        def shortest_root(word: str) -> str:
            node = root
            prefix: List[str] = []
            for char in word:
                if char not in node.children:
                    return word
                node = node.children[char]
                prefix.append(char)
                if node.is_end:
                    return "".join(prefix)
            return word

        return " ".join(shortest_root(token) for token in sentence.split())
