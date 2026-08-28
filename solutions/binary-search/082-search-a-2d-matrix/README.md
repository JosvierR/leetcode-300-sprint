# 082. Search a 2D Matrix

LeetCode: https://leetcode.com/problems/search-a-2d-matrix/

Difficulty: Medium

Pattern: Binary Search

Personal Status: TODO

## Problem in Plain English

A matrix is filled so that each row is sorted left to right and the first entry of a row is larger than the last entry of the previous row. That makes the whole grid one long increasing sequence. Decide whether a target appears anywhere in it.

## Pattern Recognition

Treat the matrix as a virtual 1D sorted array of length rows * cols. Binary search on the flattened index, then map mid back with row = mid // cols and col = mid % cols. Search space is [0, rows*cols-1]. Predicate: compare the mapped cell to the target. Monotonic because flattening a row-wise sorted matrix with row starts above the previous row's end yields a globally sorted sequence.

## Brute Force Approach

Scan every cell. Correct, but you pay for every entry even though the layout is fully ordered.

### Complexity

Time: O(m*n)

Space: O(1)

## Optimal Approach

Binary search over the flattened range. Convert the midpoint index into coordinates, read that cell, and shrink the 1D interval exactly as in ordinary binary search. No extra array is allocated; the mapping is O(1).

## Why It Works

Because each row continues after the previous row, index i in the virtual array is strictly increasing in i. The same discard argument as 1D binary search applies: everything left of a too-small cell is smaller, everything right of a too-large cell is larger.

## Walkthrough

matrix = [[2, 4, 6], [8, 10, 12], [14, 16, 18]], target = 10, so 9 virtual slots. lo=0, hi=8. mid=4 maps to (1, 1) = 10, hit. For target = 7 the same mid=4 is too big, hi=3; mid=1 maps to (0, 1)=4 which is too small, lo=2; mid=2 maps to (0, 2)=6 too small, lo=3; mid=3 maps to (1, 0)=8 too big, hi=2; lo>hi, absent.

## Complexity

Time: O(log(m*n))

Space: O(1)

## Alternative Approaches

You can binary search the first column to pick a row, then binary search that row. Same idea, two searches instead of one virtual array.

## Edge Cases

- 1x1 matrix
- Target smaller than matrix[0][0] or larger than the bottom-right cell
- Target equal to the last element of a row (the wrap into the next row is the interesting mapping)

## Common Mistakes

- Using mid % rows instead of mid % cols when recovering the column
- Binary searching each row separately (works but slower: O(m log n))
- Assuming the matrix is sorted by columns instead of as a concatenated sequence

## Interview Takeaway

When a 2D layout is globally sorted in row-major order, binary search the flattened index and map back with division and remainder.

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
