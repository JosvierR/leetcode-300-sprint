# 262. Triangle

LeetCode: https://leetcode.com/problems/triangle/

Difficulty: Medium

Pattern: 2-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

A triangle of numbers: row r has r+1 entries. From an entry you may step to either of the two touching entries on the next row. Return the minimum path sum from the apex to the base.

## Pattern Recognition

Bottom-up grid DP on a jagged array. Each cell only needs the two children already solved on the row below, so one rolling array of the last row is enough.

## Brute Force Approach

DFS from the top, branch left/right child, take min. Exponential overlapping paths.

### Complexity

Time: O(2^n)

Space: O(n)

## Optimal Approach

State: best[col] = min path sum from this column in the current row down to the base. Transition: best[col] = triangle[row][col] + min(best[col], best[col+1]) where the two values are the already-finished row below. Base: copy the last row (from the bottom, path sum is the cell itself). Order: rows from n-2 up to 0, columns left to right (or any order; they only read the row below, which sits in best[col] and best[col+1] before this row overwrites col). Space: O(n) extra, or mutate the triangle in place.

## Why It Works

Going bottom-up avoids the 'which parent' ambiguity of top-down: every cell has a well-defined pair of children. The min of those two children is the only choice that matters. Overwriting left-to-right is safe because best[col+1] is still the row below.

## Walkthrough

triangle = [[4], [2, 3], [1, 7, 5]]. Start best=[1, 7, 5]. Row [2, 3]: 2+min(1,7)=3, 3+min(7,5)=8 -> [3, 8, 5]. Apex: 4+min(3, 8)=7. Path 4-2-1.

## Complexity

Time: O(n^2)

Space: O(n)

## Edge Cases

- Single cell: that value.
- Negative numbers: min still works; do not clamp at 0.

## Common Mistakes

- Top-down in-place without extra memory: a cell's value is needed by two parents and gets overwritten.
- Stepping to col-1 and col (wrong children); the children are col and col+1 on the next row.

## Interview Takeaway

Triangle min-path: start at the base, each cell adds min of its two children.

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
