# 026. Spiral Matrix II

LeetCode: https://leetcode.com/problems/spiral-matrix-ii/

Difficulty: Medium

Pattern: Arrays & Hashing

Personal Status: TODO

## Problem in Plain English

Build an n by n matrix filled with 1..n^2 in clockwise spiral order, starting at the top-left. Same geometry as reading a spiral, except you write the next integer instead of recording an existing value.

## Pattern Recognition

Identical four-bound layer walk as spiral traversal. Allocate zeros, then fill the perimeter of the remaining square with consecutive integers. Because the target is square, the window stays square, but keep the same empty-window guards anyway so the center cell of odd n is written once.

## Brute Force Approach

Create the matrix and simulate a walking turtle with a visited grid and right-turn-on-block. Works, uses extra flags. You can also compute the coordinate of k with closed-form layer arithmetic; that is harder to get right than filling in order.

### Complexity

Time: O(n^2)

Space: O(n^2)

## Optimal Approach

matrix = n rows of n zeros. Bounds start at the full square, num starts at 1. Each layer: write left->right on top, top->bottom on right, right->left on bottom, bottom->top on left, incrementing num after every write. Stop when num would exceed n^2, which is the same moment the bounds cross. Return the matrix.

## Why It Works

The sequence 1..n^2 is just the visit order of spiralOrder on a blank grid. Filling in that order produces the unique matrix whose spiral reading is sorted. The bound invariant is unchanged: the unfilled region is always a concentric square. For odd n the last window is 1x1; the top pass writes the center and then top moves past bottom, so the reverse legs are skipped.

## Walkthrough

n = 3. Empty 3x3, num=1, bounds (0,2,0,2). Top writes 1,2,3. Right writes 4,5. Bottom writes 6,7. Left writes 8. Bounds collapse to the center. Top writes 9. Bounds cross. Matrix is [[1, 2, 3], [8, 9, 4], [7, 6, 5]].

## Complexity

Time: O(n^2)

Space: O(n^2)

## Alternative Approaches

Direction-vector turtle on a zero grid: write, step, turn right when the next cell is out of range or already nonzero. Handy if you already wrote that version for spiralOrder.

## Edge Cases

- n = 1, the matrix [[1]]
- n even, no center cell
- n odd, center must be n^2 and written once
- n = 2, a single layer with all four legs

## Common Mistakes

- [[0] * n] * n, which aliases every row to the same list
- Copying spiralOrder but forgetting to increment num on every cell
- Using n instead of n-1 for the initial right/bottom bounds
- Claiming extra space is O(1) when the output matrix is O(n^2) (the extra working space is O(1))

## Interview Takeaway

Spiral Matrix II is spiral read with a pen: same four bounds, write 1..n^2 in order.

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
