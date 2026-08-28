"""
Sprint Problem: 007
Problem: Valid Sudoku
Pattern: Arrays & Hashing
Difficulty: Medium
LeetCode: https://leetcode.com/problems/valid-sudoku/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows: List[set[str]] = [set() for _ in range(9)]
        cols: List[set[str]] = [set() for _ in range(9)]
        boxes: List[set[str]] = [set() for _ in range(9)]
        for r in range(9):
            for c in range(9):
                cell = board[r][c]
                if cell == ".":
                    continue
                box_index = (r // 3) * 3 + (c // 3)
                if cell in rows[r] or cell in cols[c] or cell in boxes[box_index]:
                    return False
                rows[r].add(cell)
                cols[c].add(cell)
                boxes[box_index].add(cell)
        return True
