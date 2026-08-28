# 214. N Queens

LeetCode: https://leetcode.com/problems/n-queens/

Difficulty: Hard

Pattern: Backtracking & Tries

Personal Status: TODO

## Problem in Plain English

Place n queens on an n by n board so none share a row, column, or diagonal. Return every distinct board as a list of n strings, with 'Q' and '.'.

## Pattern Recognition

Constraint backtracking. One queen per row, so the decision tree has depth n and branching on columns. Choice: column for this row. Constraint: column, (row-col) diagonal, and (row+col) antidiagonal are free. Recurse to row+1. Undo by removing those three marks. At depth n, serialize queens[] into strings.

## Brute Force Approach

Generate all ways to put n queens on n^2 squares and test attacks. n^n column tuples with a used-column check is already the search tree; the sets just make attacks O(1).

### Complexity

Time: O(n! * n)

Space: O(n)

## Optimal Approach

Row r tries each col. Skip if col, r-col, or r+col is taken. Record queens[r]=col, add the three keys, recurse, then remove the keys. When r hits n, build n strings from queens. Returning boards, not a count, is what this variant asks.

## Why It Works

Queens in the same column share col. Same / diagonal shares row-col. Same \ diagonal shares row+col. Those three families cover every attacking line once you already put one queen per row. Sets make the constraint check and the undo symmetric add/remove.

## Walkthrough

n = 4. Rows 0..3, columns 0..3.

Row 0, try col 0. Mark col 0, diag 0, antidiag 0.
Row 1: col 0 taken; col 1 has antidiag 2, free, but diag 0 is taken (1-1=0). col 2: diag -1, antidiag 3, free. Place.
Row 2: many attacks from (0,0) and (1,2). Continue until a complete placement, e.g. queens at (0,1), (1,3), (2,0), (3,2) which is one of the two n=4 solutions.

Each failed column is skipped by the three sets; after a dead end, remove those keys so the next column at this row is a clean choice. Two completed boards for n=4.

## Complexity

Time: O(n! * n)

Space: O(n)

## Edge Cases

- n = 1 returns [['Q']].
- n = 2 and n = 3 return [].
- n = 4 has two solutions; larger n grows fast.

## Common Mistakes

- Using row+col for both diagonals, or row-col without noticing negatives are fine in a set.
- Returning a count instead of the string boards.
- Forgetting to undo a set, which blocks later rows permanently.
- Building the board strings in the wrong orientation (column-major).

## Interview Takeaway

N-Queens: one queen per row, reject taken cols/diags/antidiags, recurse, undo, snapshot the board at depth n.

## Reference Solution

See `reference_solution.py`.

## My Solution

See `my_solution.py`.

## Personal Review

[ ] Attempted on LeetCode

[ ] Solved without help

[ ] Needed a hint

[ ] Reviewed reference solution

[ ] Re solved independently

[ ] Interview ready
