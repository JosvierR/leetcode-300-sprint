"""
Sprint Problem: 054
Problem: Fruit Into Baskets
Pattern: Sliding Window
Difficulty: Medium
LeetCode: https://leetcode.com/problems/fruit-into-baskets/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        counts: dict[int, int] = {}
        left = 0
        best = 0
        for right, fruit in enumerate(fruits):
            counts[fruit] = counts.get(fruit, 0) + 1
            while len(counts) > 2:
                left_fruit = fruits[left]
                counts[left_fruit] -= 1
                if counts[left_fruit] == 0:
                    del counts[left_fruit]
                left += 1
            best = max(best, right - left + 1)
        return best
