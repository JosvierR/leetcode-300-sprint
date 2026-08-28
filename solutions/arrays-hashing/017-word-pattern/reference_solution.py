"""
Sprint Problem: 017
Problem: Word Pattern
Pattern: Arrays & Hashing
Difficulty: Easy
LeetCode: https://leetcode.com/problems/word-pattern/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split()
        if len(pattern) != len(words):
            return False
        char_to_word: dict[str, str] = {}
        word_to_char: dict[str, str] = {}
        for ch, word in zip(pattern, words):
            mapped = char_to_word.get(ch)
            if mapped is not None and mapped != word:
                return False
            reverse = word_to_char.get(word)
            if reverse is not None and reverse != ch:
                return False
            char_to_word[ch] = word
            word_to_char[word] = ch
        return True
