"""
Sprint Problem: 214
Problem: N Queens
Pattern: Backtracking & Tries
Difficulty: Hard
LeetCode: https://leetcode.com/problems/n-queens/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        boards: List[List[str]] = []
        queens = [-1] * n
        used_cols = set()
        used_diag = set()
        used_antidiag = set()

        def snapshot() -> List[str]:
            rows: List[str] = []
            for row in range(n):
                cells = ["."] * n
                cells[queens[row]] = "Q"
                rows.append("".join(cells))
            return rows

        def place(row: int) -> None:
            if row == n:
                boards.append(snapshot())
                return
            for col in range(n):
                diag = row - col
                antidiag = row + col
                if col in used_cols or diag in used_diag or antidiag in used_antidiag:
                    continue
                queens[row] = col
                used_cols.add(col)
                used_diag.add(diag)
                used_antidiag.add(antidiag)
                place(row + 1)
                used_cols.remove(col)
                used_diag.remove(diag)
                used_antidiag.remove(antidiag)

        place(0)
        return boards
