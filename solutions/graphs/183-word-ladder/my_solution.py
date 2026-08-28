"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

from collections import defaultdict, deque
from typing import List

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        words = set(wordList)
        if endWord not in words:
            return 0

        word_len = len(beginWord)
        patterns = defaultdict(list)
        for word in words:
            for i in range(word_len):
                pattern = word[:i] + "*" + word[i + 1 :]
                patterns[pattern].append(word)

        queue = deque([(beginWord, 1)])
        seen = {beginWord}

        while queue:
            word, length = queue.popleft()
            if word == endWord:
                return length
            for i in range(word_len):
                pattern = word[:i] + "*" + word[i + 1 :]
                for neighbor in patterns[pattern]:
                    if neighbor not in seen:
                        seen.add(neighbor)
                        queue.append((neighbor, length + 1))
        return 0
