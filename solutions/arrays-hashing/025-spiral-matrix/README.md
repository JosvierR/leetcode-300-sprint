# 025. Spiral Matrix

LeetCode: https://leetcode.com/problems/spiral-matrix/

Difficulty: Medium

Pattern: Arrays & Hashing

Personal Status: TODO

## Problem in Plain English

Walk a matrix in clockwise spiral order, starting at the top-left, and return the values in the order you visit them. Every cell is visited once. The matrix need not be square.

## Pattern Recognition

Four shrinking bounds: top, bottom, left, right. Each layer peels top row left-to-right, right column top-to-bottom, bottom row right-to-left, left column bottom-to-top, then the remaining rectangle is smaller by one on each side. Guard the last two legs so a single remaining row or column is not traversed twice.

## Brute Force Approach

Simulate with a visited matrix and a direction vector that turns right whenever the next step is out of bounds or already seen. Correct, but it spends O(mn) extra flags. The bound method stores only four integers.

### Complexity

Time: O(mn)

Space: O(mn)

## Optimal Approach

Initialize top=0, bottom=m-1, left=0, right=n-1. While the window is nonempty, append matrix[top][left..right] and increment top; append matrix[top..bottom][right] and decrement right; if top still <= bottom, append matrix[bottom][right..left] and decrement bottom; if left still <= right, append matrix[bottom..top][left] and increment left. Return the collected list.

## Why It Works

The unvisited region is always an axis-aligned rectangle. The clockwise perimeter of that rectangle is exactly the four segments above, and shrinking the opposite bound after each segment keeps the invariant. After a top pass, that row is done, so top moves down; otherwise the next right-column pass would reprint the corner. A one-row window would then try a bottom pass over the same cells unless you re-check top <= bottom; the symmetric check protects a one-column window.

## Walkthrough

Matrix [[11, 12, 13], [14, 15, 16], [17, 18, 19]]. Bounds (t0,b2,l0,r2). Top: 11,12,13 then t=1. Right: 16,19 then r=1. Bottom: 18,17 then b=1. Left: 14 then l=1. Window is the center. Top: 15 then t=2. Now t=2 > b=1, stop. Order: 11,12,13,16,19,18,17,14,15.

## Complexity

Time: O(mn)

Space: O(1)

## Alternative Approaches

Direction array [(0,1),(1,0),(0,-1),(-1,0)] plus a visited set, turning when blocked. Same output, extra memory.

## Edge Cases

- A single row, where the bottom and left passes must be skipped
- A single column, where the right pass consumes everything
- 1x1
- Wide rectangle vs tall rectangle
- 2x3 and 3x2, which are the usual off-by-one traps

## Common Mistakes

- Omitting the top <= bottom / left <= right guards and duplicating the last row or column
- Using inclusive ranges incorrectly, especially the descending loops
- Shrinking all four bounds before the layer is finished
- Assuming the matrix is square

## Interview Takeaway

Spiral order is a rectangle peel: four bounds, and skip the reverse legs when the window has collapsed to a line.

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
