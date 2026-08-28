"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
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
