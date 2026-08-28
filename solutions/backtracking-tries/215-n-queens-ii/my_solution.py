"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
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
