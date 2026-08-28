"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

from typing import List

class BitTrieNode:
    def __init__(self):
        self.children = [None, None]

class Solution:
    def findMaximumXOR(self, nums: List[int]) -> int:
        root = BitTrieNode()
        high_bit = 31

        def insert(value: int) -> None:
            node = root
            for shift in range(high_bit, -1, -1):
                bit = (value >> shift) & 1
                if node.children[bit] is None:
                    node.children[bit] = BitTrieNode()
                node = node.children[bit]

        def best_xor(value: int) -> int:
            node = root
            total = 0
            for shift in range(high_bit, -1, -1):
                bit = (value >> shift) & 1
                toggled = 1 - bit
                if node.children[toggled] is not None:
                    total |= 1 << shift
                    node = node.children[toggled]
                else:
                    node = node.children[bit]
            return total

        for value in nums:
            insert(value)
        answer = 0
        for value in nums:
            answer = max(answer, best_xor(value))
        return answer
