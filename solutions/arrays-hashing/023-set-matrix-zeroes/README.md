# 023. Set Matrix Zeroes

LeetCode: https://leetcode.com/problems/set-matrix-zeroes/

Difficulty: Medium

Pattern: Arrays & Hashing

Personal Status: TODO

## Problem in Plain English

If a cell is zero, its entire row and entire column must become zero. Other nonzero values survive unless they sit on a doomed row or column. The in-place version cannot spend an extra O(m+n) boolean array; it has to remember which rows and columns to clear using the matrix itself.

## Pattern Recognition

Sentinel row and sentinel column. The first row records which columns contain a zero, the first column records which rows contain a zero, and two booleans remember whether those sentinel lines originally contained a zero so you can clear them last.

## Brute Force Approach

Copy the matrix, scan the copy for zeros, and write whole rows and columns into the original. Extra O(mn) space. Recording row and column flags in two extra arrays is the usual O(m+n) solution and is the right first answer before the interviewer asks for O(1) space.

### Complexity

Time: O(mn)

Space: O(mn)

## Optimal Approach

Scan the first row and first column to set first_row_zero and first_col_zero. Then scan the interior: on a zero at (i, j), write 0 into matrix[i][0] and matrix[0][j]. Those two lines are now markers. Second interior pass: if a cell's row marker or column marker is 0, set the cell to 0. Finally, if first_row_zero, clear row 0; if first_col_zero, clear column 0. Clearing sentinels last avoids erasing markers before they are used.

## Why It Works

A zero at (i, j) with i, j >= 1 must zero row i and column j, which you can record in a single bit each. matrix[i][0] and matrix[0][j] are exactly those bits, because the interior pass never needs the old nonzero values stored there once you have decided the row or column is doomed. The original zeros in row 0 or column 0 cannot be stored in themselves without losing the distinction 'this sentinel was a marker I wrote' vs 'this sentinel was originally zero', so they get their own booleans and a delayed wipe.

## Walkthrough

Matrix [[1, 2, 3], [4, 0, 6], [7, 8, 9]]. First row and first column have no original zeros. Interior zero at (1, 1) marks matrix[1][0] and matrix[0][1], producing [[1, 0, 3], [0, 0, 6], [7, 8, 9]]. Interior rewrite: (1, 2) dies from the row marker, (2, 1) dies from the column marker, giving [[1, 0, 3], [0, 0, 0], [7, 0, 9]]. Sentinels stay, because the original first row and column were nonzero. The lingering 0 at (0, 1) is correct: column 1 had a zero.

## Complexity

Time: O(mn)

Space: O(1)

## Alternative Approaches

Two extra boolean arrays of length m and n is simpler and usually what you code first. Constant space is the follow-up.

## Edge Cases

- Zero only in the first row, which must not be confused with a column marker you wrote
- Zero only in the first column
- Zero at (0, 0), which belongs to both sentinels
- A 1x1 matrix that is 0 or nonzero
- Already all zeros, or a matrix with no zeros at all

## Common Mistakes

- Zeroing a row as soon as you see a zero, which creates new zeros that then zero extra columns
- Clearing the first row before using it as a marker table
- Forgetting the two booleans and treating matrix[0][0] as both row and column flag
- Allocating row[] and col[] after claiming O(1) space

## Interview Takeaway

Set-matrix-zeroes in O(1) space: first row and first column are the marker arrays; wipe those two lines last.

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
