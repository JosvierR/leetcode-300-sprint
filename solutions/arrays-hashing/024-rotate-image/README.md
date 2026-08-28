# 024. Rotate Image

LeetCode: https://leetcode.com/problems/rotate-image/

Difficulty: Medium

Pattern: Arrays & Hashing

Personal Status: TODO

## Problem in Plain English

Rotate an n by n matrix 90 degrees clockwise, in place. The element at (i, j) should land at (j, n-1-i). You may not allocate a second matrix.

## Pattern Recognition

A clockwise quarter-turn is the composition of transpose and reverse-each-row. Transpose swaps (i, j) with (j, i). Reversing a row then sends that element to the mirrored column, which is exactly (j, n-1-i).

## Brute Force Approach

Allocate an n by n buffer and write matrix[j][n-1-i] = matrix[i][j], then copy back. Clear, linear extra space, usually rejected. Layer-by-layer four-way swaps also work in place without naming transpose.

### Complexity

Time: O(n^2)

Space: O(n^2)

## Optimal Approach

First transpose: for i < j, swap matrix[i][j] with matrix[j][i]. The main diagonal stays. Then reverse every row in place. Two tight nested loops plus n reversals, all O(1) extra memory.

## Why It Works

Matrix multiplication by the permutation that sends e_i to e_{n-1-i} after a transpose is the clockwise rotation. You do not need that language in an interview; you need the coordinate identity (i, j) -> (j, i) -> (j, n-1-i). Because transpose is an involution done by swaps, and row reverse is in-place, the composition never needs a copy. Counterclockwise would be transpose then reverse columns, or reverse rows then transpose.

## Walkthrough

Start with [[10, 11, 12], [13, 14, 15], [16, 17, 18]]. Transpose swaps 11/13, 12/16, 15/17 and leaves the diagonal, giving [[10, 13, 16], [11, 14, 17], [12, 15, 18]]. Reverse each row: [[16, 13, 10], [17, 14, 11], [18, 15, 12]]. Check one mapping: 12 was (0, 2) and should go to (2, 2); it sits at the bottom-right after both steps.

## Complexity

Time: O(n^2)

Space: O(1)

## Alternative Approaches

For each layer k, cycle the four edges with a temporary: top -> right -> bottom -> left. Same O(1) space, more index arithmetic.

## Edge Cases

- 1x1 matrix, a no-op
- 2x2, where every off-diagonal swap and reverse is visible
- n odd, so a center cell stays put
- Already symmetric, so transpose does nothing and only the reverses matter

## Common Mistakes

- Transposing the full square including j <= i, which swaps twice and undoes the transpose
- Reversing rows first, which produces a counterclockwise rotation if you still transpose after
- Allocating a new matrix after promising in-place
- Rotating layers but using n-i instead of n-1-i

## Interview Takeaway

Clockwise 90 degrees in place: transpose, then reverse each row.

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
