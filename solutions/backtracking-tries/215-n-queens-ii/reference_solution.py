"""
Sprint Problem: 215
Problem: N Queens II
Pattern: Backtracking & Tries
Difficulty: Hard
LeetCode: https://leetcode.com/problems/n-queens-ii/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def totalNQueens(self, n: int) -> int:
        used_cols = set()
        used_diag = set()
        used_antidiag = set()

        def place(row: int) -> int:
            if row == n:
                return 1
            total = 0
            for col in range(n):
                diag = row - col
                antidiag = row + col
                if col in used_cols or diag in used_diag or antidiag in used_antidiag:
                    continue
                used_cols.add(col)
                used_diag.add(diag)
                used_antidiag.add(antidiag)
                total += place(row + 1)
                used_cols.remove(col)
                used_diag.remove(diag)
                used_antidiag.remove(antidiag)
            return total

        return place(0)
