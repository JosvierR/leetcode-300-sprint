# 215. N Queens II

LeetCode: https://leetcode.com/problems/n-queens-ii/

Difficulty: Hard

Pattern: Backtracking & Tries

Personal Status: TODO

## Problem in Plain English

Same N-Queens placement rules, but return how many distinct solutions exist, not the boards themselves.

## Pattern Recognition

Identical decision tree to N-Queens I: choice of column, three-set constraint, recurse, undo. The leaf returns 1 instead of a snapshot, and internal nodes sum those counts.

## Brute Force Approach

Call solveNQueens and take len(boards). Extra string building is wasted if you only need a number.

### Complexity

Time: O(n! * n)

Space: O(n)

## Optimal Approach

DFS the same col/diag/antidiag search. When row == n, return 1. Otherwise accumulate place(row+1) after each legal placement and undo. No queens[] array is required.

## Why It Works

Every complete legal placement is a leaf of the same tree. Counting leaves is enough; board geometry is already enforced by the sets.

## Walkthrough

n = 1 -> 1. n = 2: row 0 col 0 blocks all of row 1; row 0 col 1 likewise. Count 0. n = 4: the same two placements as N-Queens I, so the search returns 2 without allocating strings.

## Complexity

Time: O(n!)

Space: O(n)

## Edge Cases

- n = 1 is 1.
- n = 2 and 3 are 0.
- n = 8 is 92, a classic sanity check.

## Common Mistakes

- Keeping the board-building code and still getting a wrong count because of a snapshot bug.
- Not undoing sets, so the count is 0 or 1 incorrectly.
- Off-by-one on row == n vs row == n-1.

## Interview Takeaway

N-Queens II is N-Queens I with a counter at the leaves instead of board strings.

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
