# 007. Valid Sudoku

LeetCode: https://leetcode.com/problems/valid-sudoku/

Difficulty: Medium

Pattern: Arrays & Hashing

Personal Status: TODO

## Problem in Plain English

Given a 9x9 board of digits and empty cells marked '.', decide whether the filled cells already obey Sudoku's uniqueness rules: a digit may not repeat in its row, its column, or its 3x3 box. The board does not have to be complete or uniquely solvable; only the filled digits are checked.

## Pattern Recognition

Three families of hash sets: one set per row, one per column, and one per 3x3 box. Each filled digit is a candidate membership test against those three sets. The box index is (r // 3) * 3 + (c // 3), which numbers the nine boxes left-to-right, top-to-bottom.

## Brute Force Approach

For every filled cell, scan its entire row, column, and 3x3 box looking for another copy of the same digit. That repeats a lot of comparisons (each pair in a row is examined twice). It is still O(1) because the board is 9x9, but the set approach makes the three constraints uniform and easier to get right.

### Complexity

Time: O(1)

Space: O(1)

## Optimal Approach

Create nine empty sets for rows, nine for columns, nine for boxes. Scan cells in row-major order. Skip '.'. For a digit d at (r, c), compute the box id, and if d is already in rows[r] or cols[c] or boxes[box], the board is invalid. Otherwise add d to all three. If the scan finishes, every filled digit was unique in its three units.

## Why It Works

Sudoku validity is exactly 'no duplicate in any of 27 units' (9 rows + 9 cols + 9 boxes). A set per unit records the digits already claimed by that unit. Inserting as you scan means a collision is a second claim. Empty cells contribute nothing. Incomplete boards can still be valid because unused digits simply never appear in the sets. The box formula maps a 3x3 block to a single integer 0..8 so you do not need a nested 3x3 of sets.

## Walkthrough

Suppose row 4 is ['.', '.', '7', '.', '7', '.', '.', '.', '.'] and everything else is empty. First 7 at (4, 2): box = (4//3)*3 + (2//3) = 3. Sets are empty, so add '7' to rows[4], cols[2], boxes[3]. Next 7 at (4, 4): same row set already contains '7', so return false. If the second 7 were in a different row and box as well, you would still catch a column clash the same way.

## Complexity

Time: O(1)

Space: O(1)

## Alternative Approaches

You can encode seen digits in bitmasks of size 9 instead of sets. You can also run 27 separate 'are these 9 cells unique' passes. Nested scans without extra memory work because n=9 is constant, but they are easier to get off-by-one on the box bounds.

## Edge Cases

- Completely empty board: valid, because no digit repeats.
- A duplicate only inside a box, with unique rows and columns: still invalid.
- A full valid solved grid: all 27 sets end with nine digits each.
- Digits as strings '1'..'9'; comparing to the integer 7 would miss matches.

## Common Mistakes

- Wrong box index, e.g. (r % 3) * 3 + (c % 3), which identifies the cell inside a box rather than which box it is in.
- Treating '.' as a digit and failing when several empties share a unit.
- Checking only rows and columns and forgetting the boxes.
- Reusing one set for all rows (or clearing it incorrectly) so constraints leak across units.

## Interview Takeaway

Validity is three independent uniqueness constraints. One set per row, column, and box turns each filled cell into three O(1) membership tests.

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
